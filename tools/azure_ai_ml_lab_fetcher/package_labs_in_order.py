#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import shutil
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from urllib.request import Request, urlopen

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36"
REPO_OWNER = "microsoftlearning"
REPOS = ["mslearn-azure-ml", "mslearn-ai-studio"]
GITHUB_PAGES_RE = re.compile(
    r"^https://microsoftlearning\.github\.io/(?P<repo>[^/]+)/Instructions/(?P<file>[^?#]+)",
    re.IGNORECASE,
)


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
class RepoLab:
    repo: str
    repo_path: str
    file_name: str
    download_url: str
    html_url: str
    in_original_list: bool


def normalize_lab_key(file_name: str) -> str:
    stem = Path(file_name).stem.lower()
    return stem.replace("_", "-")


def http_get_text(url: str, timeout: int = 25) -> str:
    req = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json, text/plain, text/markdown, text/html"})
    with urlopen(req, timeout=timeout) as resp:
        charset = resp.headers.get_content_charset() or "utf-8"
        return resp.read().decode(charset, errors="replace")


def github_api_json(url: str) -> Any:
    return json.loads(http_get_text(url))


def parse_bookmarked_github_lab_keys(bookmarks_path: Path) -> dict[str, set[str]]:
    parser = BookmarkParser()
    parser.feed(bookmarks_path.read_text(encoding="utf-8"))

    keys: dict[str, set[str]] = {}
    for url, _ in parser.links:
        match = GITHUB_PAGES_RE.match(url)
        if not match:
            continue
        repo = match.group("repo")
        file_name = Path(match.group("file")).name
        keys.setdefault(repo, set()).add(normalize_lab_key(file_name))
    return keys


def list_instruction_files(repo: str, path: str = "Instructions") -> list[dict[str, str]]:
    api_url = f"https://api.github.com/repos/{REPO_OWNER}/{repo}/contents/{path}"
    data = github_api_json(api_url)
    files: list[dict[str, str]] = []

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
                files.append(
                    {
                        "path": item_path,
                        "name": item_name,
                        "download_url": item.get("download_url", ""),
                        "html_url": item.get("html_url", ""),
                    }
                )

    return files


def lab_sort_key(lab: RepoLab) -> tuple[int, str, str]:
    stem = Path(lab.file_name).stem
    match = re.match(r"^(\d+)([A-Za-z]?)", stem)
    if match:
        num = int(match.group(1))
        letter = match.group(2).lower()
        letter_rank = letter if letter else ""
    else:
        num = 999
        letter_rank = ""
    return (num, letter_rank, stem.lower())


def sanitize_name(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "-", name).strip("-")


def build_readme(bundle_dir: Path, labs: list[RepoLab], saved_files: list[str]) -> None:
    lines: list[str] = []
    lines.append("# Lab Bundle (Ordered)")
    lines.append("")
    lines.append("Use the `Order` column to complete labs from top to bottom.")
    lines.append("")
    lines.append("| Order | Repo | Lab file | Included in original list | Local file | Source |")
    lines.append("|---:|---|---|---|---|---|")

    for idx, (lab, local_file) in enumerate(zip(labs, saved_files), start=1):
        included = "✅" if lab.in_original_list else "❌"
        lines.append(
            f"| {idx} | {lab.repo} | {lab.file_name} | {included} | {local_file} | {lab.html_url} |"
        )

    lines.append("")
    lines.append("## Legend")
    lines.append("")
    lines.append("- ✅ = in your original bookmark list")
    lines.append("- ❌ = not in your original bookmark list")

    (bundle_dir / "README.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    root = Path(__file__).resolve().parent
    bookmarks_path = root / "lab_urls.html"
    bundle_dir = root / "lab_bundle"

    bookmarked_keys = parse_bookmarked_github_lab_keys(bookmarks_path)

    all_labs: list[RepoLab] = []
    for repo in REPOS:
        print(f"Scanning {repo}...")
        entries = list_instruction_files(repo)
        for entry in entries:
            file_name = entry["name"]
            key = normalize_lab_key(file_name)
            all_labs.append(
                RepoLab(
                    repo=repo,
                    repo_path=entry["path"],
                    file_name=file_name,
                    download_url=entry["download_url"],
                    html_url=entry["html_url"],
                    in_original_list=key in bookmarked_keys.get(repo, set()),
                )
            )

    ordered_labs: list[RepoLab] = []
    for repo in REPOS:
        repo_labs = [lab for lab in all_labs if lab.repo == repo]
        repo_labs.sort(key=lab_sort_key)
        ordered_labs.extend(repo_labs)

    if bundle_dir.exists():
        shutil.rmtree(bundle_dir)
    bundle_dir.mkdir(parents=True, exist_ok=True)

    saved_files: list[str] = []
    for idx, lab in enumerate(ordered_labs, start=1):
        print(f"[{idx}/{len(ordered_labs)}] Downloading {lab.repo_path}")
        content = http_get_text(lab.download_url)
        ext = Path(lab.file_name).suffix.lower() or ".md"
        stem = Path(lab.file_name).stem
        local_name = f"{idx:03d}-{lab.repo}-{sanitize_name(stem)}{ext}"
        (bundle_dir / local_name).write_text(content, encoding="utf-8")
        saved_files.append(local_name)

    build_readme(bundle_dir, ordered_labs, saved_files)

    print(f"Done. Packaged {len(ordered_labs)} labs into {bundle_dir}")
    print(f"Open: {bundle_dir / 'README.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
