#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
import time
from dataclasses import dataclass, asdict
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin
from urllib.request import Request, urlopen

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36"


class BookmarkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[tuple[str, str]] = []
        self._current_href: str | None = None
        self._buffer: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() != "a":
            return
        href = dict(attrs).get("href")
        if href:
            self._current_href = href
            self._buffer = []

    def handle_data(self, data: str) -> None:
        if self._current_href is not None:
            self._buffer.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "a" and self._current_href is not None:
            title = "".join(self._buffer).strip()
            self.links.append((self._current_href, title))
            self._current_href = None
            self._buffer = []


class LabContentParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self.meta_description = ""
        self.h1: list[str] = []
        self.h2: list[str] = []
        self.h3: list[str] = []
        self._capture_title = False
        self._capture_tag: str | None = None
        self._buffer: list[str] = []
        self._text_chunks: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t == "title":
            self._capture_title = True
            self._buffer = []
        elif t in {"h1", "h2", "h3"}:
            self._capture_tag = t
            self._buffer = []
        elif t == "meta":
            attrs_map = {k.lower(): (v or "") for k, v in attrs}
            if attrs_map.get("name", "").lower() == "description" and attrs_map.get("content"):
                self.meta_description = attrs_map["content"].strip()

    def handle_data(self, data: str) -> None:
        text = data.strip()
        if self._capture_title or self._capture_tag:
            self._buffer.append(data)
        if text:
            self._text_chunks.append(text)

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t == "title" and self._capture_title:
            self.title = self._clean("".join(self._buffer))
            self._capture_title = False
            self._buffer = []
        elif self._capture_tag == t:
            heading = self._clean("".join(self._buffer))
            if heading:
                if t == "h1":
                    self.h1.append(heading)
                elif t == "h2":
                    self.h2.append(heading)
                elif t == "h3":
                    self.h3.append(heading)
            self._capture_tag = None
            self._buffer = []

    @property
    def page_text(self) -> str:
        text = " ".join(self._text_chunks)
        text = self._clean(text)
        return text

    @staticmethod
    def _clean(text: str) -> str:
        no_ws = re.sub(r"\s+", " ", unescape(text or "")).strip()
        return no_ws


@dataclass
class LabRecord:
    source_title: str
    url: str
    status: str
    resolved_url: str = ""
    page_title: str = ""
    meta_description: str = ""
    h1: str = ""
    h2: str = ""
    h3: str = ""
    page_text: str = ""
    html_file: str = ""
    error: str = ""


def parse_bookmarks(bookmark_file: Path) -> list[tuple[str, str]]:
    parser = BookmarkParser()
    parser.feed(bookmark_file.read_text(encoding="utf-8"))
    deduped: dict[str, str] = {}
    for url, title in parser.links:
        if url not in deduped:
            deduped[url] = title
    return [(u, t) for u, t in deduped.items()]


def fetch_url(url: str, timeout: int, retries: int) -> tuple[str, str]:
    last_error = ""
    current_url = url
    for attempt in range(1, retries + 1):
        req = Request(current_url, headers={"User-Agent": USER_AGENT})
        try:
            with urlopen(req, timeout=timeout) as resp:
                body_bytes = resp.read()
                final_url = resp.geturl() or current_url
                charset = resp.headers.get_content_charset() or "utf-8"
                body = body_bytes.decode(charset, errors="replace")
                return final_url, body
        except HTTPError as ex:
            last_error = f"HTTP {ex.code}"
            if 300 <= ex.code < 400 and ex.headers.get("Location"):
                current_url = urljoin(current_url, ex.headers["Location"])
            else:
                time.sleep(0.8 * attempt)
        except URLError as ex:
            last_error = f"URL error: {ex.reason}"
            time.sleep(0.8 * attempt)
        except TimeoutError:
            last_error = "Timeout"
            time.sleep(0.8 * attempt)
        except Exception as ex:  # noqa: BLE001
            last_error = str(ex)
            time.sleep(0.8 * attempt)
    raise RuntimeError(last_error or "Unknown fetch error")


def parse_page(html: str) -> LabContentParser:
    parser = LabContentParser()
    parser.feed(html)
    return parser


def make_html_filename(url: str, index: int) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", url).strip("-").lower()
    slug = slug[:100] if slug else "lab"
    digest = hashlib.sha1(url.encode("utf-8")).hexdigest()[:10]
    return f"{index:03d}-{slug}-{digest}.html"


def build_records(
    urls: Iterable[tuple[str, str]],
    timeout: int,
    retries: int,
    pause: float,
    html_dir: Path | None,
) -> list[LabRecord]:
    urls = list(urls)
    records: list[LabRecord] = []
    total = len(urls)

    for i, (url, source_title) in enumerate(urls, start=1):
        print(f"[{i}/{total}] Fetching {url}", flush=True)
        try:
            final_url, html = fetch_url(url, timeout=timeout, retries=retries)
            parsed = parse_page(html)
            html_file = ""
            if html_dir is not None:
                html_filename = make_html_filename(url, i)
                html_path = html_dir / html_filename
                html_path.write_text(html, encoding="utf-8", errors="replace")
                html_file = str(html_path)
            record = LabRecord(
                source_title=source_title,
                url=url,
                status="ok",
                resolved_url=final_url,
                page_title=parsed.title,
                meta_description=parsed.meta_description,
                h1=" | ".join(parsed.h1),
                h2=" | ".join(parsed.h2),
                h3=" | ".join(parsed.h3),
                page_text=parsed.page_text,
                html_file=html_file,
            )
        except Exception as ex:  # noqa: BLE001
            record = LabRecord(
                source_title=source_title,
                url=url,
                status="error",
                error=str(ex),
            )
        records.append(record)
        if pause > 0:
            time.sleep(pause)

    return records


def write_outputs(records: list[LabRecord], output_base: Path) -> tuple[Path, Path]:
    json_path = output_base.with_suffix(".json")
    csv_path = output_base.with_suffix(".csv")

    json_path.write_text(
        json.dumps([asdict(r) for r in records], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(asdict(records[0]).keys()) if records else [])
        if records:
            writer.writeheader()
            for rec in records:
                writer.writerow(asdict(rec))

    return json_path, csv_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch lab pages from a bookmarks HTML export.")
    parser.add_argument("--bookmarks", default="lab_urls.html", help="Path to bookmarks HTML file")
    parser.add_argument("--out", default="labs_data", help="Output base filename (without extension)")
    parser.add_argument("--timeout", type=int, default=25, help="HTTP timeout in seconds")
    parser.add_argument("--retries", type=int, default=3, help="Retries per URL")
    parser.add_argument("--pause", type=float, default=0.3, help="Pause between requests (seconds)")
    parser.add_argument("--save-html-dir", default="labs_html", help="Folder to save raw HTML pages")
    args = parser.parse_args()

    bookmark_file = Path(args.bookmarks)
    if not bookmark_file.exists():
        print(f"Bookmark file not found: {bookmark_file}", file=sys.stderr)
        return 1

    urls = parse_bookmarks(bookmark_file)
    if not urls:
        print("No URLs found in bookmarks file.")
        return 1

    print(f"Found {len(urls)} unique URLs")
    html_dir = Path(args.save_html_dir) if args.save_html_dir else None
    if html_dir is not None:
        html_dir.mkdir(parents=True, exist_ok=True)

    records = build_records(
        urls,
        timeout=args.timeout,
        retries=args.retries,
        pause=args.pause,
        html_dir=html_dir,
    )

    output_base = Path(args.out)
    json_path, csv_path = write_outputs(records, output_base)
    ok_count = sum(1 for r in records if r.status == "ok")
    err_count = len(records) - ok_count

    print(f"Done. OK: {ok_count}, Errors: {err_count}")
    print(f"JSON: {json_path}")
    print(f"CSV:  {csv_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
