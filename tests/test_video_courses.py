# The video series page shows a card for every course in _data/video_courses.yml,
# and links each learning hour that names that course in its `video_course` front matter.
from pathlib import Path

import yaml

from built_site import read_page

SERIES_PAGE = "learning_hours/series/learning_hours_with_video.html"


def load_video_courses():
    with open("_data/video_courses.yml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def front_matter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    return yaml.safe_load(text.split("---", 2)[1]) or {}


def learning_hour_front_matters():
    for path in sorted(Path("_learning_hours").rglob("*.md")):
        yield path, front_matter(path)


def learning_hours_with_a_video_course():
    for path, page in learning_hour_front_matters():
        if page.get("video_course"):
            yield path.relative_to("_learning_hours").with_suffix(".html")


def test_series_page_has_a_card_for_every_course():
    html = read_page(SERIES_PAGE)

    for key, course in load_video_courses().items():
        assert "utm_source=sammancoaching.org" in course["url"], f"The {key} course URL has no utm tag."
        assert f'href="{course["url"]}"' in html, f"No card for the {key} course."


def test_series_page_links_every_learning_hour_with_a_video_course():
    html = read_page(SERIES_PAGE)
    learning_hours = list(learning_hours_with_a_video_course())

    assert learning_hours, "No learning hour has video_course front matter."
    for learning_hour in learning_hours:
        assert f'href="/learning_hours/{learning_hour.as_posix()}"' in html, f"No link to {learning_hour}."


def test_every_course_is_named_by_a_learning_hour():
    named_courses = {page.get("video_course") for _, page in learning_hour_front_matters()}

    for key in load_video_courses():
        assert key in named_courses, f"No learning hour has video_course: {key}."
