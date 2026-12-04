import os
from pathlib import Path

# Folder the tests build the site into, kept apart from the dev server's _site
# so tests and a running `jekyll serve` don't overwrite each other.
SITE = Path(os.environ.get("SITE_DIR", "_site_test"))
