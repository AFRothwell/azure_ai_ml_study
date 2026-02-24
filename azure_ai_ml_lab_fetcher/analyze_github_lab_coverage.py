#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36"
REPO_OWNER = "microsoftlearning"
REPOS = ["mslearn-azure-ml", "mslearn-ai-studio"]


class BookmarkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[tuple[str, str]] = []
        self._href: str | None = None
        self._buffer: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() != "a":
            return
        href = dict(attrs).get("href")
        if href:
            self._href = href
            self._buffer = []

    def handle_data(self, data: str) -> None:
        if self._href is not None:
            self._buffer.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "a" and self._href is not None:
            self.links.append((self._href, "".join(self._buffer).strip()))
            self._href = None
            self._buffer = []


@dataclass
class GitHubBookmark:
    url: str
    source_title: str
    repo: str
    lab_file: str
    lab_key: str


@dataclass
class FetchResult:
    status: str
    title: str = ""
    error: str = ""


TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.IGNORECASE | re.DOTALL)
GITHUB_PAGES_RE = re.compile(
    r"^https://microsoftlearning\.github\.io/(?P<repo>[^/]+)/Instructions/(?P<file>[^?#]+)",
    re.IGNORECASE,
)


def normalize_lab_key(file_name: str) -> str:
    stem = Path(file_name).stem.lower()
    return stem.replace("_", "-")


def parse_bookmarks(bookmarks_path: Path) -> list[GitHubBookmark]:
    parser = BookmarkParser()
    parser.feed(bookmarks_path.read_text(encoding="utf-8"))

    items: list[GitHubBookmark] = []
    seen: set[str] = set()
    for url, title in parser.links:
        if url in seen:
            continue
        seen.add(url)
        match = GITHUB_PAGES_RE.match(url)
        if not match:
            continue
        repo = match.group("repo")
        lab_file = Path(match.group("file")).name
        items.append(
            GitHubBookmark(
                url=url,
                source_title=title,
                repo=repo,
                lab_file=lab_file,
                lab_key=normalize_lab_key(lab_file),
            )
        )
    return items


def http_get_text(url: str, timeout: int = 25) -> str:
    req = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json, text/html"})
    with urlopen(req, timeout=timeout) as resp:
        charset = resp.headers.get_content_charset() or "utf-8"
        return resp.read().decode(charset, errors="replace")


def fetch_bookmark_page(url: str) -> FetchResult:
    try:
        html = http_get_text(url)
        title_match = TITLE_RE.search(html)
        title = unescape(re.sub(r"\s+", " ", title_match.group(1)).strip()) if title_match else ""
        return FetchResult(status="ok", title=title)
    except HTTPError as ex:
        return FetchResult(status="error", error=f"HTTP {ex.code}")
    except URLError as ex:
        return FetchResult(status="error", error=f"URL error: {ex.reason}")
    except Exception as ex:  # noqa: BLE001
        return FetchResult(status="error", error=str(ex))


def github_api_json(url: str) -> Any:
    text = http_get_text(url)
    return json.loads(text)


def list_instruction_files(repo: str, path: str = "Instructions") -> list[str]:
    api_url = f"https://api.github.com/repos/{REPO_OWNER}/{repo}/contents/{path}"
    data = github_api_json(api_url)
    files: list[str] = []

    if not isinstance(data, list):
        return files

    for item in data:
        item_type = item.get("type")
        item_path = item.get("path", "")
        item_name = item.get("name", "")
        if item_type == "dir":
            files.extend(list_instruction_files(repo, item_path))
        elif item_type == "file":
            ext = Path(item_name).suffix.lower()
            if ext in {".md", ".html"}:
                files.append(item_path)

    return files


def build_markdown_matrix(
    repo_files: dict[str, list[str]],
    bookmarks_by_repo: dict[str, list[GitHubBookmark]],
    bookmarked_by_repo: dict[str, dict[str, GitHubBookmark]],
    fetch_results: dict[str, FetchResult],
) -> str:
    lines: list[str] = []
    lines.append("# GitHub Lab Coverage Matrix")
    lines.append("")
    lines.append("This compares labs in the two Microsoft Learning repos against your original bookmark list.")
    lines.append("")

    for repo in REPOS:
        all_files = repo_files.get(repo, [])
        bookmark_map = bookmarked_by_repo.get(repo, {})
        included = sum(1 for p in all_files if normalize_lab_key(Path(p).name) in bookmark_map)
        lines.append(f"## {repo}")
        lines.append("")
        lines.append(f"- Total repo labs/files scanned: **{len(all_files)}**")
        lines.append(f"- Included in original bookmarks: **{included}**")
        lines.append(f"- Missing from original bookmarks: **{len(all_files) - included}**")
        lines.append("")
        lines.append("| Lab file | Included in original list | Bookmarked URL | Fetch | Page title/error |")
        lines.append("|---|---|---|---|---|")

        for repo_path in sorted(all_files, key=lambda p: p.lower()):
            lab_file = Path(repo_path).name
            key = normalize_lab_key(lab_file)
            bookmark = bookmark_map.get(key)
            included_cell = "✅" if bookmark else "❌"

            if bookmark:
                fetch = fetch_results.get(bookmark.url)
                if fetch and fetch.status == "ok":
                    fetch_cell = "✅"
                    details = fetch.title.replace("|", "\\|") if fetch.title else "(no title)"
                elif fetch:
                    fetch_cell = "❌"
                    details = fetch.error.replace("|", "\\|")
                else:
                    fetch_cell = "—"
                    details = ""
                url_cell = bookmark.url
            else:
                fetch_cell = "—"
                details = ""
                url_cell = ""

            lines.append(f"| {lab_file} | {included_cell} | {url_cell} | {fetch_cell} | {details} |")

        lines.append("")

        repo_keys = {normalize_lab_key(Path(p).name) for p in all_files}
        extras = [b for b in bookmarks_by_repo.get(repo, []) if b.lab_key not in repo_keys]
        if extras:
            lines.append("### Extra bookmarked links not in current repo lab file list")
            lines.append("")
            lines.append("| Bookmarked URL | Fetch | Page title/error |")
            lines.append("|---|---|---|")
            for extra in sorted(extras, key=lambda b: b.url.lower()):
                fetch = fetch_results.get(extra.url)
                if fetch and fetch.status == "ok":
                    fetch_cell = "✅"
                    details = fetch.title.replace("|", "\\|") if fetch.title else "(no title)"
                elif fetch:
                    fetch_cell = "❌"
                    details = fetch.error.replace("|", "\\|")
                else:
                    fetch_cell = "—"
                    details = ""
                lines.append(f"| {extra.url} | {fetch_cell} | {details} |")
            lines.append("")

    return "\n".join(lines)


def main() -> int:
    root = Path(__file__).resolve().parent
    bookmarks_path = root / "lab_urls.html"
    output_md = root / "lab_coverage_matrix.md"
    output_json = root / "github_bookmark_fetch_results.json"

    bookmarks = parse_bookmarks(bookmarks_path)
    print(f"Found {len(bookmarks)} unique GitHub lab links in bookmarks")

    fetch_results: dict[str, FetchResult] = {}
    for idx, item in enumerate(bookmarks, start=1):
        print(f"[{idx}/{len(bookmarks)}] Fetching {item.url}")
        fetch_results[item.url] = fetch_bookmark_page(item.url)

    repo_files: dict[str, list[str]] = {}
    for repo in REPOS:
        print(f"Scanning repo Instructions: {repo}")
        repo_files[repo] = list_instruction_files(repo)

    bookmarked_by_repo: dict[str, dict[str, GitHubBookmark]] = {}
    bookmarks_by_repo: dict[str, list[GitHubBookmark]] = {}
    for item in bookmarks:
        if item.repo not in REPOS:
            continue
        bookmarks_by_repo.setdefault(item.repo, []).append(item)
        bookmarked_by_repo.setdefault(item.repo, {})[item.lab_key] = item

    md = build_markdown_matrix(repo_files, bookmarks_by_repo, bookmarked_by_repo, fetch_results)
    output_md.write_text(md, encoding="utf-8")

    output_payload = {
        "bookmarks_total": len(bookmarks),
        "fetch_results": {
            url: {"status": res.status, "title": res.title, "error": res.error}
            for url, res in fetch_results.items()
        },
        "repo_totals": {repo: len(files) for repo, files in repo_files.items()},
    }
    output_json.write_text(json.dumps(output_payload, indent=2, ensure_ascii=False), encoding="utf-8")

    ok = sum(1 for r in fetch_results.values() if r.status == "ok")
    err = len(fetch_results) - ok
    print(f"Done. GitHub fetch OK: {ok}, Errors: {err}")
    print(f"Matrix: {output_md}")
    print(f"Fetch details: {output_json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
