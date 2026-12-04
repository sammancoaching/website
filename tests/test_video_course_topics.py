# A learning hour theme page whose theme names a `video_course_topic` in _data/themes.yml
# shows a "Learning on your own?" box linking to that topic page on the training site.
import pytest

from built_site import read_page

BOX_HEADING = "Learning on your own?"


@pytest.mark.parametrize("theme_page, topic", [
    ("small_steps", "tdd"),
    ("test_design", "tdd"),
    ("legacy", "legacy-code"),
    ("refactoring", "legacy-code"),
    ("testable_design", "ood"),
])
def test_mapped_theme_page_links_to_its_topic(theme_page, topic):
    html = read_page(f"learning_hours/{theme_page}.html")

    assert BOX_HEADING in html
    assert f'href="https://training.sammancoaching.org/p/{topic}?utm_source=sammancoaching.org"' in html


def test_unmapped_theme_page_has_no_box():
    html = read_page("learning_hours/test_doubles.html")

    assert BOX_HEADING not in html
    assert "training.sammancoaching.org/p/" not in html
