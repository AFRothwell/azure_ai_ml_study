from __future__ import annotations

import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright


def _project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _output_dir() -> Path:
    return _project_root() / "textbook" / "assets" / "generated" / "screenshots"


def main() -> int:
    parser = argparse.ArgumentParser(description="Capture textbook chapter screenshots from a running Streamlit app.")
    parser.add_argument("--base-url", default="http://localhost:8501", help="Running Streamlit base URL")
    parser.add_argument(
        "--chapters",
        nargs="+",
        default=["2.1.1", "2.1.2"],
        help="Chapter refs to capture",
    )
    args = parser.parse_args()

    out_dir = _output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1440, "height": 2200})

        for chapter in args.chapters:
            page.goto(f"{args.base_url}?chapter={chapter}", wait_until="networkidle")
            page.wait_for_timeout(1500)
            target = out_dir / f"{chapter}.png"
            page.screenshot(path=str(target), full_page=True)
            print(f"Captured: {target}")

        browser.close()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
