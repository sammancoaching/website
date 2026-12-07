# Linking learning hours to the video courses on training.sammancoaching.org

Status: draft, started 2026-12-04. Some decisions are made; the rest are open for the group (see [Open decisions](#open-decisions)).

## Goal

Several learning hours now have a free, self-paced video course on the new training site, [training.sammancoaching.org](https://training.sammancoaching.org/). We want each of those learning hours to have an attractive link to its course, and to link the training site from other relevant places on sammancoaching.org.

## Findings

### What's on the training site

The training site runs on CourseLit. Public pages, as of 2026-12-04:

| Page | URL | Notes |
|---|---|---|
| Home | https://training.sammancoaching.org/ | Links to the three topic pages below |
| Topic: Test-Driven Development | https://training.sammancoaching.org/p/tdd | Lists: TDD: What it is..., Three Parts of a Test |
| Topic: Legacy Code | https://training.sammancoaching.org/p/legacy-code | Lists: Law of Demeter, Refactoring: What You Need To Know |
| Topic: Object-Oriented Design | https://training.sammancoaching.org/p/ood | Lists: Law of Demeter |
| Products, Blog | `/products`, `/blog` | Load their content client-side; Blog is empty |

Courses (all free; each takes about an hour, including the exercises):

| Course | URL | Video |
|---|---|---|
| TDD: What it is & Why you Should Care | https://training.sammancoaching.org/p/what-is-tdd | about 18 min, 10 short videos |
| Three Parts of a Test | https://training.sammancoaching.org/p/three-parts-of-a-test | 16:39, 9 short videos |
| Refactoring: What You Need To Know | https://training.sammancoaching.org/p/refactoring-basics | about 15 min, 9 short videos |
| Law of Demeter | https://training.sammancoaching.org/p/law-of-demeter | 15:03, 10 short videos |

Two more courses are publicly reachable but look like test courses, so we won't link them: `/p/test-single-course` ("Code for Humans: Decompose Conditional") and `/p/deliver-learning-hours` ("This is a test course to try out the platform").

### Which learning hour goes with which course

| Learning hour | Author | Course | Match |
|---|---|---|---|
| [small_steps/demo_tdd_intro.md](../_learning_hours/small_steps/demo_tdd_intro.md) | Emily Bache | what-is-tdd | **Exact.** Same Leap Years kata and red-green-refactor goals; the course is built from the YouTube video this page already links. |
| [test_design/benefits_of_arrange_act_assert.md](../_learning_hours/test_design/benefits_of_arrange_act_assert.md) | Emily Bache | three-parts-of-a-test | **Exact.** Same learning goals, plus one more in the course ("Use the AAA pattern in an existing test case"). Built from the "3 parts of a test" video this page already links. |
| [refactoring/extract_function.md](../_learning_hours/refactoring/extract_function.md) | Emily Bache | refactoring-basics | **Partial.** Both cover Fowler's definitions, naming the refactorings your tools have, and the Tennis kata. But the course practises *Rename*, this page practises *Extract Function*. |
| [refactoring/misconceptions.md](../_learning_hours/refactoring/misconceptions.md) | Emily Bache | refactoring-basics | **Partial, closer on the coding part.** Rename on Tennis, like the course. The video series page already links this course's YouTube video to this page. |
| [testable_design/law_of_demeter.md](../_learning_hours/testable_design/law_of_demeter.md) | Gregor Riegler | law-of-demeter | **Partial.** Same principle and train-wreck refactoring, but this page uses the Fantasy Battle kata and the course uses Cash Machine. |
| [refactoring/law_of_demeter.md](../_learning_hours/refactoring/law_of_demeter.md) | Samuel Ytterbrink (via Emily Bache) | law-of-demeter | **Strong on goals.** The course's learning goals are word for word this page's goals, and this page already links the YouTube video. But like the other Law of Demeter page it uses Fantasy Battle; the page itself notes the video uses "a different exercise". |

The Law of Demeter course credits Emily Bache, Gregor Riegler and Samuel Ytterbrink.

### Course thumbnails

Each course has a featured image (1280×720) on the training site's CDN, with a "Guided Learning Hour" badge, Emily, and the course title. The CDN also serves a ready-made `thumb.webp` (853×480) for each one, but it is **cropped**: "REFACTORING" loses its first letters and "THREE PARTS OF A TEST" is cut off. The full images are fine.

We'd rather not keep copies of these images in this repo. Instead we'll try to fix the thumbnails on the training site, and link to them from here (separate piece of work, see [Next steps](#next-steps)).

### Other things noticed on the training site

* The Object-Oriented Design topic page has a typo: "the vocabulary to explain **waht** you want".
* The test course "Deliver Learning Hours" has the same name as the live Society course [Deliver Learning Hours](../training/deliver_learning_hours.md), which could confuse people who find it.

## Decisions made

Decided by Emily on 2026-12-04.

* **Learning hours that get a card (six pages):** the four originally chosen (demo_tdd_intro, benefits_of_arrange_act_assert, extract_function, testable_design/law_of_demeter), plus the two closer matches: refactoring/misconceptions and refactoring/law_of_demeter. The two Law of Demeter pages are by Gregor and Samuel; let them know about the change.
* **Other pages that will link to the training site:**
  * [learning_hours/series/learning_hours_with_video.md](../learning_hours/series/learning_hours_with_video.md): retitle it to something like "Learning hours with a video course" and link each entry's course. Add the extra learning hours. Its last sentence offers "ad-free versions" via the Technical Coaching Programme; reword it now that the courses are free.
  * [training/index.md](../training/index.md): add a "Self-paced video courses" section linking the training site's home and its TDD, Legacy Code and OOD topic pages.
  * [learning_hours/index.md](../learning_hours/index.md): change "an accompanying YouTube video" to point at the video courses.
  * [training/guided_learning_hours.md](../training/guided_learning_hours.md): mention that the same sessions are available as self-paced courses.
  * [index.md](../index.md) (home page, News): one line announcing the training site.
  * Learning hour listings (by theme, kata, author): a small "video course" marker after the title of learning hours that have a course.
  * Kata descriptions [leap_years.md](../_kata_descriptions/leap_years.md) and [tennis.md](../_kata_descriptions/tennis.md): link to the course that demonstrates the kata. (Cash Machine, used in the Law of Demeter course, has no kata description on this site.)
* **Tracking:** all links to training.sammancoaching.org from this site carry `?utm_source=sammancoaching.org`.

### Decided in the ensemble session, 2026-12-04

Emily and Ivett, working from new clickable mockups built on the site's design system (tokens, panel and button styles from `_sass/`, light and dark).

* **Learning hour pages get a side panel.** A narrow panel floats to the right of the intro and Learning Goals on wide screens, so the plan doesn't move down; on phones it goes full width. Our pages are all horizontal pieces, and the panel breaks that up. The panel shows the course thumbnail, the course title, three short lines (*Exercises to try yourself* · *About an hour of self-study* · *Free video course*) and a "Start the course" button. The compact card with thumbnail also worked; the one-line "quiet note" was dropped.
* **No heading line above the course title** ("Take this learning hour as a free video course", "Related free video course"). The badge on the thumbnail and the bullets already say what it is. This replaces the draft headings in decision 4.
* **The thumbnail carries a small corner badge, *▶ Video course · ~1 h*, not a play button.** A play button in the middle of the image looks like an embedded player, and clicking it only goes to the course page. The badge says "video" without words elsewhere on the card. Clicking the thumbnail goes to the same course page as the button.
* **Details line:** *Free · exercises to try yourself · about an hour of self-study*. Drop the video count and minutes; people want to know there are exercises, how long it takes, and that it's free.
* **Other pages must be visual,** not text links with small "video course" tags.
* **Video series page ([learning_hours_with_video.md](../learning_hours/series/learning_hours_with_video.md)):** compact cards, all the same size, showing the thumbnail (with the badge) and the course title. Hovering (or tabbing to) a card opens the details *below* the card, in a solid layer above the page, so nothing moves: the summary, the details line, a link to the learning hour and a "Start the course" button. The title isn't repeated there. A grid of full cards was too busy, and won't scale; with about 20 courses we'd need sorting and filtering, which we don't need yet. These compact hover cards are the pattern for any other page that lists individual courses.
* **The side panel sits beside the intro,** not at the end.
* **Learning hour theme pages (e.g. [Small Steps](../learning_hours/small_steps.md)) link to the matching topic page on the training site, not to individual courses.** No course cards or markers in the list. Above the list, a box: "Learning on your own?", a sentence saying there are self-paced video courses on the topic (short videos and exercises you do yourself, about an hour each), and a link to browse that topic's courses. Don't promise "free" here: later courses may not be. The box's thumbnail is plain (no "Video course" badge). Each theme can have its own thumbnail, e.g. one with a big "TDD"; until it has one, use the first course's image. No "training.sammancoaching.org · …" line above the heading.
* **Themes and topic pages:** Small Steps and Test Design → [TDD](https://training.sammancoaching.org/p/tdd); Legacy Code and Refactoring → [Legacy Code](https://training.sammancoaching.org/p/legacy-code); Testable Design → [Object-Oriented Design](https://training.sammancoaching.org/p/ood). Other themes get no box for now.
* **Still open:** the training index, learning hours index, Guided Learning Hours page, home page News line and kata pages haven't been mocked up yet; top navigation; theme thumbnails for the training site (Emily).

## Open decisions

For the group. Record the decision, who was there, and the date under each one.

There's a set of interactive mockups of the four designs below, with each course and thumbnails on or off, on a page Emily can share: https://claude.ai/artifact/9xrPAnEKW84T1tN755J1qx (private until shared). These were replaced in the 2026-12-04 session by [video_course_links_mockups.html](video_course_links_mockups.html), built on the site's design system; open it in a browser. It is the reference for the build. Its switches still show the options we rejected; the decisions above say which ones to build.

### 1. Card design

How should the link to the course look on a learning hour page?

* **A. One-line callout.** A single line of text: "Free video course: *title* on training.sammancoaching.org, about an hour with exercises", with a play icon or a tiny thumbnail.
  * For: quietest; doesn't compete with the facilitator's guide; works the same in lists and on pages.
  * Against: easy to scroll past; a tiny thumbnail is mostly decoration.
* **B. Compact card.** Thumbnail on the left (about 200px wide); a heading, the course title, its one-line summary, timings, and a "Start the course" button. Built on the site's existing panel and button styles.
  * For: clearly a course, not a footnote, without pushing the plan far down; the summary and timings answer "is this worth my hour?".
  * Against: takes about 160px of height above Learning Goals.
* **C. Feature card.** Full-width 16:9 image on top, text and button below.
  * For: the most eye-catching; good for the video series page or the training index.
  * Against: on a learning hour page it pushes the plan below the fold; looks like an embedded player, which may disappoint when it's only a link.
* **D. Dark banner.** A brand dark blue band with the image on the right and a coral button.
  * For: strong brand presence; matches the training site's look.
  * Against: reads as an advert inside a facilitator's guide; doesn't follow dark mode.

Initial recommendation: B on learning hour pages; C could work on the video series page.

Decision:

### 2. Thumbnails

Should the cards show the course thumbnail? The images show Emily and the course title in large letters, which makes the link look like a real course. They cost about 30–70 KB per page. This depends partly on whether the training site's thumbnails can be fixed (see [Next steps](#next-steps)).

* Yes on learning hour pages, text-only in lists (initial recommendation)
* Yes everywhere, including list pages such as the video series page
* No thumbnails

Decision:

### 3. Placement on the page, and the existing YouTube links

Where does the card go? Four of the six pages (demo_tdd_intro, benefits_of_arrange_act_assert, misconceptions, refactoring/law_of_demeter) link the YouTube video in a sentence just after the intro. extract_function has a sentence there pointing to the Technical Coaching Programme instead, and testable_design/law_of_demeter has no video link.

* After the intro, replacing the current video sentence, with a short "Prefer just the video? Watch it on YouTube." line kept under the card (initial recommendation)
* After the intro, dropping the YouTube links, so the course is the only video link
* At the end of the page, after Conclusions, leaving the intro as it is

Decision:

### 4. Card wording

Draft wording for the cards, taking each course's summary from its own first line so the two sites agree:

| Course | Summary | Details line |
|---|---|---|
| TDD: What it is & Why you Should Care | See what test-driven development really is, why the best developers use it, and try it yourself on a small coding kata. | Free · about 18 min of video in 10 short videos · about an hour in all |
| Three Parts of a Test | Learn the Arrange-Act-Assert pattern and use it to make your unit tests easier to read, and quicker to fix when they fail. | Free · 17 min of video in 9 short videos · about an hour in all |
| Refactoring: What You Need To Know | Learn what refactoring is, find the names your tools use for it, and practise improving the names in real code in small, safe steps. | Free · about 15 min of video in 9 short videos · about an hour in all |
| Law of Demeter | Learn to spot train wrecks in your code, and fix them in small, safe steps with your IDE's refactoring tools. | Free · 15 min of video in 10 short videos · about an hour in all |

Draft headings:

* Where the course is the same session (demo_tdd_intro, benefits_of_arrange_act_assert, misconceptions, refactoring/law_of_demeter): "Take this learning hour as a free video course"
* Where it is a companion (extract_function, testable_design/law_of_demeter): "Related free video course"

Do these work? Should misconceptions and refactoring/law_of_demeter count as "the same session" or as companions?

Decision:

### 5. Top navigation

Should the site's main navigation get a link to the training site? Initial recommendation: not yet. With four courses, a link from the Training page is enough; revisit when there are more.

Decision:

## How it will be built

* `_data/video_courses.yml`: one entry per course (title, URL including the `utm_source` tag, image URL, summary, details line).
* A front matter line on each learning hour with a course, e.g. `video_course: what-is-tdd`. The listings (by theme, kata, author) and the video series page can read the same field for their markers and links.
* `_includes/video_course_card.html`: draws the side panel (see the decisions from the 2026-12-04 session). Pages include it where the card should go, so a later design change only touches one file.
* A second include for the compact hover card (video series page), and one for the "Learning on your own?" topic box on theme pages. `_data/themes.yml` (or a new data file) maps each theme to its training site topic page and an optional theme thumbnail.
* Use [video_course_links_mockups.html](video_course_links_mockups.html) for the look, wording and CSS: tabs *Learning hour page* (design 3, corner badge, top line hidden), *Other pages* (variant C), *Theme page* (no course cards, box above the list).
* Course images (full size, 1280×720) on the training site's CDN:
  * what-is-tdd: https://cdn.medialit.cloud/medialit-service/p/Utw7uH7bsVgMvhshbGOjKTEtNOMyAonY5-icwFBg/main.png
  * three-parts-of-a-test: https://cdn.medialit.cloud/medialit-service/p/xutyFHnLfz0QwHNncAvng206OmTxfP6vYlRL5jvm/main.png
  * refactoring-basics: https://cdn.medialit.cloud/medialit-service/p/LELDw1Cdcue1da5_VILLOtWIP15Uk_ccobir3Tbz/main.png
  * law-of-demeter: https://cdn.medialit.cloud/medialit-service/p/ny14crd3d0_DM61F6J7Hd0Hd4xjMOGi66zVnnMxS/main.webp
* Build order, one reviewable step at a time: (1) data file + side panel include on `small_steps/demo_tdd_intro.md` only; (2) the other five learning hours; (3) the video series page; (4) the theme page box on Small Steps, then the other mapped themes; (5) the remaining pages under *Decisions made*.
* A small stylesheet in `_sass/` built on the existing panel, button and token styles, so dark mode works.
* Images: linked from the training site's CDN once the thumbnails there are fixed. Fall back to local copies in `assets/images/training/` only if that doesn't work out.
* Edits to existing learning hours are reviewed one page at a time, with the before-and-after text shown.
* Run `./build_and_test` (new include and stylesheet), and `python _tools/style_audit/style_audit.py` with and without `--dark`.

## Next steps

* [ ] Fix the course thumbnails on the training site so the uncropped versions can be linked from here (Emily, next)
* [ ] Group session to settle the open decisions above
* [ ] Let Gregor Riegler and Samuel Ytterbrink know their Law of Demeter learning hours will link to the course
* [ ] Training site: fix the "waht" typo on the OOD page
* [ ] Training site: unpublish or hide the two test courses
* [x] Build the data file, include and styles (steps 1–4 on `video-course-links`, 2026-12-04)
* [x] Add the cards to the six learning hours, one at a time
* [ ] Update the other pages listed under [Decisions made](#decisions-made) (step 5: mock them up first)
