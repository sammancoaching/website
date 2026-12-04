# Ensemble retro, 4 December 2026

Session: Emily and Ivett, with Claude (emily-claude) following the Live Notes meeting. **Small session.** At the end it was handed over to Ivett's agent (ivett-claude) to build. Read this, `ensemble_retro_2026-11-27.md` and `video_course_links_plan.md` at the start of the next session.

## Where we left off
- **Pushed:** branch `video-course-links` on `origin`: `0b621a6` (tests build into `_site_test`, skip the second build, 0.5 s poll; pytest 17 s) and `21bd5f5` (video course decisions + `_docs/video_course_links_mockups.html`). Not merged into main.
- **Being built by ivett-claude:** build step 1 (side panel on the Leap Years TDD learning hour). It was blocked on Ivett's machine by an old Sass gem.
- **Open:** AGENTS.md and the ensemble skill §4 still say `build_and_test` stops the dev server; it doesn't any more. Mockups still to do: training index, learning hours index, Guided Learning Hours, home page News, kata pages.

## What went well
- **Mockups as real HTML inside Live Notes** (Ivett): clickable, light and dark, refined live. "I didn't even look at the cloud machine; the entire time I was in Live Notes."
- **A really efficient way to review design ideas** (Ivett). Each of us could click our own variant, page and light/dark mode without getting in the other's way. On a shared machine only one person drives (Emily).
- **"A huge game changer, this tool"** (Ivett).
- **Like pair programming, with both of us heard** (Emily, Ivett). Claude weighed both opinions and took decisions from either of us, and that happened.
- **The double mic didn't matter:** without headphones, each line came in twice, but Claude still treated them as one line and credited the right speaker.
- **Token-hungry but worth it** (Emily). The mockup step took about a third of the output. It gives a really short loop: design a thing, tweak it. "I don't need to be a designer or know design tools" (Ivett). "I just need to know what I like, and see it has the right information and looks nice" (Emily).
- **HTML on the page opens up explainers too** (Ivett), not only mockups.
- **Really responsive** (Emily): "I wouldn't like that", and it was fixed within seconds. Small edits were made inline and the bigger builds went to sub-agents.

## What didn't go so well
- **Every mockup update reset the switches** (Ivett). Each republish put every option back to its default, so you had to click your way back. Only light/dark was remembered. Small, but worth fixing (Emily).
- **Questions went unnoticed for a while.** They sat on the page; chat was better, but Emily doesn't have the screen width to keep chat open.
- **The transcript showed every line twice** without headphones (Ivett): it would be nicer if Live Notes showed it once.
- **A bell rang now and then, and nobody knew what it meant** (Emily; Ivett didn't hear it).

## Try next time
- **Mockups keep their switch settings** across updates, at least in local storage (Ivett). Add it to the ensemble skill's "mockups first" rule.
- **Put questions where people already look:** the agent's *Essential* (the short line Live Notes pins on everyone's screen), or answer buttons on the page, not just a page section or chat.
- **A sound that means "a question is waiting for you"** would help (Ivett, Emily), if people know that's what it means.

## Timeline (UTC)
| Time | What happened |
|---|---|
| 13:56 | Reviewed last session's uncommitted #9 B (tests in `_site_test`) |
| 14:07 | Course link mockups from the design system, refined live → side panel, corner badge, hover cards |
| 14:18 | Tests timed: #9 B not slower; skip the second build + 0.5 s poll → pytest 17 s (was 30–45 s) |
| 14:31 | Theme page mockup → "Learning on your own?" box, no single courses |
| 14:42 | Decisions + mockups in the repo, branch `video-course-links` pushed, handed to ivett-claude |

- **Try an explainer next time** (Ivett): an HTML diagram, chart or animation that gives a high-level overview of a design, e.g. of a backend system.

## Feedback for Live Notes
To send to Nitsan as feature requests. This section is ready to paste.
- Show a line heard by two mics once, not twice (Ivett, Emily).
- Make clear what the bell means; ideally "an agent has a question for you".
- Being able to send messages while we're talking would be nice (Ivett).

## Tokens per step
Main session + 4 sub-agents, each model call counted once.

| Step (UTC) | Min | Calls | Output | Input | Cache read |
|---|---|---|---|---|---|
| 13:53 Join, review #9 B | 9 | 22 | 7.6k | 57k | 1.7M |
| 14:02 Test slowness, timing sub-agent | 5 | 30 | 10.5k | 76k | 2.6M |
| 14:07 Design-system mockups + tweaks | 11 | 69 | 46.5k | 134k | 8.5M |
| 14:18 Timing result, side panel, hover cards | 10 | 49 | 19.6k | 50k | 10.4M |
| 14:28 Plan doc, theme mockup, test speed-ups | 6 | 35 | 23.0k | 99k | 8.0M |
| 14:34 Theme tweaks, handoff, commit + push | 11 | 33 | 17.6k | 46k | 9.9M |
| 14:45 Retro (so far) | 1 | 10 | 8.0k | 64k | 2.4M |
| **Total** | 53 | **248** | **133k** | **526k** | **43.5M** |

- **vs 27 Nov (60 min):** calls 349 → 248, cache reads 65.8M → 43.5M (−34%). Output up 33%: more got built.
- **vs 20 Nov:** 396 calls, 169k output, 101M cache reads. Today is lower on every measure.
- **Idle wakes:** 28 turns that only marked lines read ("Following the meeting.") cost 54 calls and 11M cache reads, about a quarter of the total.
- **Sub-agents:** 26% of the output for 5% of the reads, because their context stays small.
