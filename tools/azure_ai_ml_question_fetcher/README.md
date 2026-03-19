# DP-100 Practice Assessment Tracker

Usage:

- Ensure `chromedriver` is installed and on your PATH and matches your Chrome version.
- Create a virtualenv and install dependencies:

```bash
python -m venv .venv
.venv\Scripts\activate    # Windows
pip install -r requirements.txt
```

- Run the tracker (it will open Chrome using a persistent profile folder `./chrome_profile_dp100`):

```bash
python main.py
```

Behavior and flags:

- By default the script will wait for you to login and press Enter before starting, and will automatically select the first option and click `Check your answer` for each question.
 - By default the script will wait for you to login and press Enter before starting, and will automatically select the first option(s) and click `Check your answer` for each question.
   - For single-choice (radio) questions it selects the first option.
   - For multi-select (checkbox) questions it will select two options by default or try to parse the required number from the question text (e.g., "Choose two").
- To disable automatic answer/checking use `--no-auto-check`.
- To skip waiting for Enter after login use `--no-wait`.

Examples:

```bash
# Default: waits for you to login and press Enter, auto-checks each question
python main.py

# If you prefer to start immediately without waiting
python main.py --no-wait

# If you want to manually check answers (do not auto-answer)
python main.py --no-auto-check
```

Workflow:

- The script opens the assessment URL in Chrome. Log in and start the practice assessment normally.
- For each question the script will:
  - Extract the question text and up to 4 options.
  - Wait for you to click "Check your answer" so the correct option and rationale are revealed.
  - Capture which option is correct, any rationale text and links.
  - Persist data to `dp100_questions.db` and export CSVs at run end.
- After each run, run `python check_data.py` to check for data quality issues like duplicates, incomplete entries, and mojibake.

Files produced:

- `dp100_questions.db` — SQLite DB with `questions`, `runs`, and `attempts` tables.
- `dp100_questions_bank.csv` — exported question bank.
- `runs/dp100_run_<run_id>_attempts.csv` — attempts for the run.

CSV export format

dp100_questions_bank.csv

Columns:

question_hash

text_hash

question_text

options_json (JSON array of all option texts)

question_type

is_complete

correct_indices_json

correct_texts_json

rationale_text

rationale_links

raw_html

first_seen_utc

last_seen_utc

runs/dp100_run_<run_id>_attempts.csv

Columns:

run_id

seen_utc

question_progress

question_hash

page_url

is_duplicate (computed via whether it existed before run start)

- The script intentionally does not auto-answer or click "Check your answer"; it waits for your manual interaction.
- If a question does not change after clicking Next, the script will refresh once and then stop if still unchanged.
