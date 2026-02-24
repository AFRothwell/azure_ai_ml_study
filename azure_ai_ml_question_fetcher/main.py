#!/usr/bin/env python3
"""
DP-100 Practice Assessment Tracker

Usage:
  python main.py

Notes:
  - Opens Chrome with a persistent profile folder `./chrome_profile_dp100` to allow manual login.
  - Requires ChromeDriver on PATH compatible with installed Chrome and the `selenium` package.
"""
import argparse
import csv
import hashlib
import json
import os
import sqlite3
import sys
import time
import uuid
from datetime import datetime, timezone

from selenium import webdriver
from selenium.common.exceptions import (
    NoSuchElementException,
    TimeoutException,
    WebDriverException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Config
ASSESSMENT_URL = (
    "https://learn.microsoft.com/en-us/credentials/certifications/azure-data-scientist/practice/assessment?"
    "assessment-type=practice&assessmentId=62&practice-assessment-type=certification&source=docs"
)
PROFILE_DIR = os.path.join(os.getcwd(), "chrome_profile_dp100")
DB_PATH = os.path.join(os.getcwd(), "dp100_questions.db")
QUESTIONS_CSV = os.path.join(os.getcwd(), "dp100_questions_bank.csv")

# Timeouts
WAIT_SHORT = 5
WAIT_MED = 15
WAIT_LONG = 600  # wait up to 10 minutes for user to click "Check your answer"


def now_iso():
    return datetime.now(timezone.utc).isoformat()


def normalize_text(s: str) -> str:
    return clean_text(s).lower()


def clean_text(s: str) -> str:
    """Clean text by fixing common mojibake and normalizing."""
    if s is None:
        return ""
    # Attempt to fix mojibake: encode as latin-1, decode as utf-8
    try:
        s = s.encode('latin-1').decode('utf-8')
    except (UnicodeDecodeError, UnicodeEncodeError):
        pass  # If it fails, keep original
    # Normalize whitespace
    s = s.replace("\r\n", "\n").replace("\r", "\n")
    # Collapse multiple spaces
    import re
    s = re.sub(r'\s+', ' ', s).strip()
    return s


def contains_mojibake(s: str) -> bool:
    """Check if text contains common mojibake characters."""
    mojibake_chars = ['â€™', 'â€œ', 'â€', 'â€“', 'â€”', 'Â®', 'Â™', 'Â£', 'Â€']
    return any(char in s for char in mojibake_chars)


def question_hash(question_text: str, options: list) -> tuple[str, str]:
    """Return (text_hash, full_hash)"""
    clean_q = clean_text(question_text)
    clean_opts = [clean_text(o) for o in options]
    text_hash_src = clean_q.lower()
    full_hash_src = text_hash_src + "\n" + "\n".join(o.lower() for o in clean_opts)
    text_hash = hashlib.sha256(text_hash_src.encode("utf-8")).hexdigest()
    full_hash = hashlib.sha256(full_hash_src.encode("utf-8")).hexdigest()
    return text_hash, full_hash


def ensure_db(conn: sqlite3.Connection):
    c = conn.cursor()
    c.execute(
        """
        CREATE TABLE IF NOT EXISTS questions (
            question_hash TEXT PRIMARY KEY,
            text_hash TEXT,
            question_text TEXT NOT NULL,
            options_json TEXT NOT NULL,
            question_type TEXT NULL,
            is_complete INTEGER DEFAULT 0,
            correct_indices_json TEXT NULL,
            correct_texts_json TEXT NULL,
            rationale_text TEXT NULL,
            rationale_links TEXT NULL,
            raw_html TEXT NULL,
            first_seen_utc TEXT NOT NULL,
            last_seen_utc TEXT NOT NULL
        )
        """
    )
    # Add text_hash column if not exists
    try:
        c.execute("ALTER TABLE questions ADD COLUMN text_hash TEXT")
    except sqlite3.OperationalError:
        pass  # Column already exists
    
    # Populate text_hash for existing rows if NULL
    c.execute("SELECT question_hash, question_text, options_json FROM questions WHERE text_hash IS NULL")
    rows = c.fetchall()
    for qh, qt, oj in rows:
        try:
            opts = json.loads(oj)
            th, _ = question_hash(qt, opts)
            c.execute("UPDATE questions SET text_hash = ? WHERE question_hash = ?", (th, qh))
        except:
            pass  # Skip if can't parse
    conn.commit()
    c.execute(
        """
        CREATE TABLE IF NOT EXISTS runs (
            run_id TEXT PRIMARY KEY,
            started_utc TEXT NOT NULL,
            finished_utc TEXT NULL,
            assessment_url TEXT NOT NULL,
            questions_seen INTEGER DEFAULT 0,
            new_questions_added INTEGER DEFAULT 0,
            duplicates_seen INTEGER DEFAULT 0
        )
        """
    )
    c.execute(
        """
        CREATE TABLE IF NOT EXISTS attempts (
            run_id TEXT NOT NULL,
            question_hash TEXT NOT NULL,
            question_progress TEXT NULL,
            page_url TEXT NOT NULL,
            seen_utc TEXT NOT NULL,
            PRIMARY KEY (run_id, question_hash)
        )
        """
    )
    conn.commit()


def export_csv_bank(conn: sqlite3.Connection, csv_path: str):
    c = conn.cursor()
    c.execute(
        "SELECT question_hash, text_hash, question_text, options_json, question_type, is_complete,"
        " correct_indices_json, correct_texts_json, rationale_text, rationale_links, raw_html,"
        " first_seen_utc, last_seen_utc FROM questions ORDER BY first_seen_utc"
    )
    rows = c.fetchall()
    with open(csv_path, "w", newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow([
            "question_hash",
            "text_hash",
            "question_text",
            "options_json",
            "question_type",
            "is_complete",
            "correct_indices_json",
            "correct_texts_json",
            "rationale_text",
            "rationale_links",
            "raw_html",
            "first_seen_utc",
            "last_seen_utc",
        ])
        for r in rows:
            writer.writerow(r)


def export_csv_attempts(conn: sqlite3.Connection, run_id: str, out_path: str):
    c = conn.cursor()
    c.execute(
        "SELECT run_id, seen_utc, question_progress, question_hash, page_url,"
        " CASE WHEN (select 1 from questions q where q.question_hash = attempts.question_hash and q.first_seen_utc < (select started_utc from runs where run_id = ?)) IS NOT NULL THEN 1 ELSE 0 END as is_duplicate"
        " FROM attempts WHERE run_id = ? ORDER BY seen_utc",
        (run_id, run_id),
    )
    rows = c.fetchall()
    with open(out_path, "w", newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow([
            "run_id",
            "seen_utc",
            "question_progress",
            "question_hash",
            "page_url",
            "is_duplicate",
        ])
        for r in rows:
            writer.writerow(r)


def start_driver(profile_dir: str):
    options = webdriver.ChromeOptions()
    options.add_argument(f"--user-data-dir={profile_dir}")
    # Don't run headless: user must interactively login and click 'Check your answer'
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    try:
        driver = webdriver.Chrome(options=options)
    except WebDriverException as e:
        print("Error starting Chrome WebDriver:", e)
        print("Ensure ChromeDriver is installed and on PATH and matches your Chrome version.")
        raise
    driver.maximize_window()
    return driver


def safe_text(elem):
    try:
        return elem.text.strip()
    except Exception:
        return ""


def main():
    parser = argparse.ArgumentParser(description='DP-100 Practice Assessment Tracker')
    parser.add_argument('--no-auto-check', action='store_true', help='Disable automatic checking (script will not auto-select/click answers)')
    parser.add_argument('--no-wait', action='store_true', help='Do not wait for Enter after login (by default the script waits for you to login and press Enter)')
    args = parser.parse_args()

    auto_check = not args.no_auto_check
    wait_for_enter = not args.no_wait

    print("DP-100 Practice Assessment Tracker starting...")

    os.makedirs(PROFILE_DIR, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    ensure_db(conn)

    run_id = uuid.uuid4().hex
    started_utc = now_iso()
    c = conn.cursor()
    c.execute(
        "INSERT INTO runs (run_id, started_utc, assessment_url) VALUES (?, ?, ?)",
        (run_id, started_utc, ASSESSMENT_URL),
    )
    conn.commit()

    driver = start_driver(PROFILE_DIR)
    driver.get(ASSESSMENT_URL)

    if wait_for_enter:
        input('Press Enter once you have logged in and navigated to the first question...')

    # Wait for user to log in / page to load
    wait = WebDriverWait(driver, WAIT_MED)
    try:
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'fieldset[aria-label="question-legend"]')))
    except TimeoutException:
        print("Timeout waiting for question fieldset. Make sure" \
        " you're signed in and assessment started.")

    seen = 0
    new_added = 0
    duplicates = 0

    prev_hash = None

    # Pre-capture existing question_hashes to detect duplicates at run start
    cur = conn.cursor()
    cur.execute("SELECT question_hash FROM questions")
    existing_before = set(r[0] for r in cur.fetchall())

    while True:
        try:
            # Wait for question legend to exist
            wait = WebDriverWait(driver, WAIT_MED)
            wait.until(EC.presence_of_element_located((By.ID, "question-legend")))
        except TimeoutException:
            print("No question found; finishing run.")
            break

        try:
            q_el = driver.find_element(By.ID, "question-legend")
            progress_el = driver.find_element(By.CSS_SELECTOR, 'label[for="assessment-progress-description"]')
        except NoSuchElementException:
            print("Essential elements missing; ending run.")
            break

        question_text = safe_text(q_el)
        progress_text = safe_text(progress_el)

        # Extract options (support radio and checkbox inputs)
        inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="radio"].radio-dot, input[type="checkbox"].radio-dot')
        if not inputs:
            inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="radio"], input[type="checkbox"]')

        options = []
        option_values = []
        input_entries = []
        for inp in inputs:
            try:
                val = inp.get_attribute("value") or ""
                inp_type = (inp.get_attribute("type") or "").lower()
                label = inp.find_element(By.XPATH, './ancestor::label[1]')
                label_text = ""
                # Prefer .radio-label-text if exists
                try:
                    radio_label = label.find_element(By.CSS_SELECTOR, '.radio-label-text')
                    label_text = safe_text(radio_label)
                except NoSuchElementException:
                    pass
                if not label_text:
                    # Fallback to label textContent, but exclude child result areas
                    label_text = label.get_attribute('textContent').strip()
                    # Remove any child elements that might be result banners
                    try:
                        result_divs = label.find_elements(By.CSS_SELECTOR, '.result-area, .correct-banner, .incorrect-banner')
                        for rd in result_divs:
                            rd_text = rd.get_attribute('textContent') or ""
                            label_text = label_text.replace(rd_text, "").strip()
                    except Exception:
                        pass
            except Exception:
                label_text = ""
                val = inp.get_attribute("value") if inp else ""
                inp_type = (inp.get_attribute("type") or "").lower() if inp else "radio"
            option_values.append(val)
            options.append(label_text)
            input_entries.append({"elem": inp, "type": inp_type, "value": val, "label": label_text})

        # Detect question type
        question_type = "MultiSelect" if any(ie["type"] == "checkbox" for ie in input_entries) else "SingleSelect"

        # Determine completeness
        non_empty_options = [o for o in options if o.strip()]
        is_complete = 1 if len(non_empty_options) >= 2 else 0

        # Store raw HTML if incomplete
        raw_html = None
        if is_complete == 0:
            try:
                fieldset = driver.find_element(By.CSS_SELECTOR, 'fieldset[aria-label="question-legend"]')
                raw_html = fieldset.get_attribute('outerHTML')
            except Exception:
                pass

        # Ensure we always have four option placeholders if possible
        while len(options) < 4:
            options.append("")
            option_values.append("")

        text_hash, full_hash = question_hash(question_text, options[:4])

        # Clean texts for storage
        clean_question_text = clean_text(question_text)
        clean_options = [clean_text(o) for o in options]

        # Deduplicate/upsert question by text_hash
        now = now_iso()
        cur = conn.cursor()
        cur.execute("SELECT question_hash, is_complete FROM questions WHERE text_hash = ?", (text_hash,))
        existing = cur.fetchone()
        if existing:
            existing_hash, existing_complete = existing
            if existing_complete == 0 and is_complete == 1:
                # Heal: update with complete data
                cur.execute(
                    "UPDATE questions SET question_hash = ?, question_text = ?, options_json = ?, question_type = ?, is_complete = ?, raw_html = ?, last_seen_utc = ? WHERE text_hash = ?",
                    (full_hash, clean_question_text, json.dumps(clean_options, ensure_ascii=False), question_type, is_complete, raw_html, now, text_hash),
                )
                print(f"Healed incomplete question: {text_hash}")
            else:
                # Just update last_seen
                cur.execute("UPDATE questions SET last_seen_utc = ? WHERE text_hash = ?", (now, text_hash))
            duplicates += 1
        else:
            cur.execute(
                "INSERT INTO questions (question_hash, text_hash, question_text, options_json, question_type, is_complete, raw_html, first_seen_utc, last_seen_utc) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (full_hash, text_hash, clean_question_text, json.dumps(clean_options, ensure_ascii=False), question_type, is_complete, raw_html, now, now),
            )
            new_added += 1
            print(f"New question added: {text_hash}")

        # Use full_hash for attempts
        q_hash = full_hash

        # Insert attempt if not present for this run
        cur.execute("SELECT 1 FROM attempts WHERE run_id = ? AND question_hash = ?", (run_id, q_hash))
        if cur.fetchone() is None:
            cur.execute(
                "INSERT INTO attempts (run_id, question_hash, question_progress, page_url, seen_utc) VALUES (?, ?, ?, ?, ?)",
                (run_id, q_hash, progress_text, driver.current_url, now),
            )
            conn.commit()

        print(f"Seen: {seen+1} | Progress: {progress_text} | Hash: {q_hash[:8]}...")

        # If auto_check is enabled, pick first option(s) and click the Check button automatically
        if auto_check:
            # Determine if multi-select (checkbox) question
            multi = any(e['type'] == 'checkbox' for e in input_entries)

            # Try to detect target number to pick from question text (e.g., "Choose two")
            def detect_count_from_text(t: str):
                if not t:
                    return None
                import re

                t_low = t.lower()
                # Words mapping
                words_map = {'one':1,'two':2,'three':3,'four':4,'five':5,'six':6}
                for w,nv in words_map.items():
                    if w in t_low and ('choose ' + w) in t_low or (w + ' answers') in t_low:
                        return nv
                m = re.search(r'(?:choose|select|pick)\s+(\d+)', t_low)
                if m:
                    try:
                        return int(m.group(1))
                    except Exception:
                        return None
                m2 = re.search(r'(\d+)\s+(?:answers|options)', t_low)
                if m2:
                    try:
                        return int(m2.group(1))
                    except Exception:
                        return None
                return None

            target_count = detect_count_from_text(question_text) or detect_count_from_text(progress_text) or (2 if multi else 1)

            if multi:
                # select up to target_count checkboxes (first N)
                to_select = min(target_count, len(input_entries))
                selected = 0
                for entry in input_entries:
                    if selected >= to_select:
                        break
                    try:
                        elem = entry['elem']
                        driver.execute_script("arguments[0].scrollIntoView(true);", elem)
                        try:
                            elem.click()
                        except Exception:
                            driver.execute_script('arguments[0].click();', elem)
                        selected += 1
                    except Exception:
                        continue
                print(f'Auto-selected {selected} checkbox option(s)')
            else:
                # select the first radio option
                try:
                    if input_entries:
                        first_elem = input_entries[0]['elem']
                        try:
                            driver.execute_script("arguments[0].scrollIntoView(true);", first_elem)
                        except Exception:
                            pass
                        try:
                            first_elem.click()
                        except Exception:
                            driver.execute_script("arguments[0].click();", first_elem)
                except Exception:
                    pass

            # click the Check your answer button
            try:
                check_btn = driver.find_element(By.ID, 'checkUserAnswer')
                try:
                    if check_btn.is_enabled():
                        check_btn.click()
                        print('Auto-clicked "Check your answer"')
                except Exception:
                    try:
                        driver.execute_script('arguments[0].scrollIntoView(true);', check_btn)
                        driver.execute_script('arguments[0].click();', check_btn)
                        print('Auto-clicked "Check your answer" via script')
                    except Exception:
                        pass
            except NoSuchElementException:
                # No check button available; continue to wait for correctness marker
                pass

        # Wait for correctness to be revealed (either by script or user)
        try:
            wait = WebDriverWait(driver, WAIT_LONG)
            wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'label.quiz-choice.is-correct')))
        except TimeoutException:
            print("Timed out waiting for correctness to be revealed; ending run.")
            break

        # Extract correctness and rationale
        correct_text = ""
        correct_indices = []
        correct_texts = []
        try:
            correct_labels = driver.find_elements(By.CSS_SELECTOR, 'label.quiz-choice.is-correct')
            for cl in correct_labels:
                txt = clean_text(safe_text(cl))
                correct_texts.append(txt)
                norm_txt = normalize_text(txt)
                for i, opt in enumerate(options[:4]):
                    if normalize_text(opt) == norm_txt:
                        correct_indices.append(i + 1)
                        break
        except Exception:
            pass

        rationale_text = ""
        rationale_links = []
        try:
            r_el = driver.find_element(By.ID, "rationale")
            rationale_text = safe_text(r_el)
            link_els = r_el.find_elements(By.CSS_SELECTOR, 'a[href]')
            for le in link_els:
                href = le.get_attribute("href")
                if href:
                    rationale_links.append(href)
        except NoSuchElementException:
            pass

        rationale_text = clean_text(rationale_text)

        # Update question with correctness/rationale if available
        if (correct_indices and len(correct_indices) > 0) or rationale_text:
            cur.execute(
                "UPDATE questions SET correct_indices_json = ?, correct_texts_json = ?, rationale_text = ?, rationale_links = ?, last_seen_utc = ? WHERE question_hash = ?",
                (
                    json.dumps(correct_indices, ensure_ascii=False),
                    json.dumps(correct_texts, ensure_ascii=False),
                    rationale_text,
                    json.dumps(rationale_links, ensure_ascii=False),
                    now,
                    q_hash,
                ),
            )
            conn.commit()

        # Click Next
        import re
        match = re.search(r'Question (\d+) of 50', progress_text)
        if match and int(match.group(1)) == 50:
            print("Reached the last question; ending run.")
            seen += 1
            break
        try:
            next_btn = driver.find_element(By.ID, "next-button")
            # Only click Next after correctness revealed (we waited already)
            next_btn.click()
        except NoSuchElementException:
            print("Next button not found; assuming end of assessment.")
            seen += 1
            break

        # Wait for question change
        changed = False
        for _ in range(10):
            time.sleep(1)
            try:
                wait.until(EC.presence_of_element_located((By.ID, "question-legend")))
                new_q = safe_text(driver.find_element(By.ID, "question-legend"))
                # quick compute new hash candidates (only question text + option text update when available)
                # We'll check change by question_text for simplicity
                if normalize_text(new_q) != normalize_text(question_text):
                    changed = True
                    break
            except Exception:
                pass

        if not changed:
            if seen >= 49:
                print("Likely last question, not refreshing.")
            else:
                print("Question did not change after Next; refreshing page once.")
                driver.refresh()
                try:
                    wait.until(EC.presence_of_element_located((By.ID, "question-legend")))
                    new_q = safe_text(driver.find_element(By.ID, "question-legend"))
                    if normalize_text(new_q) != normalize_text(question_text):
                        changed = True
                except Exception:
                    pass

        seen += 1

        # Stop condition
        if seen >= 50:
            print("Reached target of 50 questions; ending run.")
            break

    # Finalize run
    finished_utc = now_iso()
    cur.execute(
        "UPDATE runs SET finished_utc = ?, questions_seen = ?, new_questions_added = ?, duplicates_seen = ? WHERE run_id = ?",
        (finished_utc, seen, new_added, duplicates, run_id),
    )
    conn.commit()

    # Exports
    export_csv_bank(conn, QUESTIONS_CSV)
    attempts_csv = os.path.join(os.getcwd(), "runs", f"dp100_run_{run_id}_attempts.csv")
    export_csv_attempts(conn, run_id, attempts_csv)

    print(f"Run complete: {seen} questions processed")
    print(f"New questions added: {new_added}")
    print(f"Duplicates seen: {duplicates}")
    print(f"DB: {DB_PATH}")
    print(f"Questions CSV: {QUESTIONS_CSV}")
    print(f"Attempts CSV: {attempts_csv}")

    driver.quit()
    conn.close()


if __name__ == "__main__":
    main()
