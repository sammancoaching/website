import os
from pathlib import Path

# Folder the tests build the site into, kept apart from the dev server's _site
# so tests and a running `jekyll serve` don't overwrite each other.
SITE = Path(os.environ.get("SITE_DIR", "_site_test"))


def read_page(relative_path):
    page_path = SITE / relative_path
    assert page_path.exists(), f"{page_path} was not generated. Run 'bundle exec jekyll build -d {SITE}' first."
    return page_path.read_text(encoding="utf-8")
