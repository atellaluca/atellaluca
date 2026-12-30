"""Build both public CVs and maintain the original English asset URL."""
from pathlib import Path
import shutil
import subprocess

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "docs" / "assets"
ENGLISH = "Luca-Atella-CV.pdf"


def main() -> None:
    subprocess.run(["poetry", "run", "mkdocs", "build", "--strict"], cwd=ROOT, check=True)
    (ASSETS / "cv").mkdir(exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page()
        page.emulate_media(media="print")
        page.route("https://**/*", lambda route: route.abort())
        for prefix, filename in [("", ENGLISH), ("it", "Luca-Atella-CV-IT.pdf")]:
            source = ROOT / "site" / prefix / "cv-pdf" / "index.html"
            page.goto(source.as_uri(), wait_until="networkidle")
            page.locator(".cv-pdf h1").wait_for()
            target = ASSETS / "cv" / filename
            page.pdf(path=str(target), format="A4", prefer_css_page_size=True)
            print(target)
        browser.close()
    shutil.copyfile(ASSETS / "cv" / ENGLISH, ASSETS / ENGLISH)


if __name__ == "__main__":
    main()
