# Ensemble retro, 11 December 2026

Session: Emily and Willem, with Claude (emily-claude) following the Live Notes meeting. **A research session, not a build session:** no code in this repository changed. The topic was CourseLit, the platform behind training.sammancoaching.org. Read this and `ensemble_retro_2026-12-04.md` at the start of the next session.

## Where we left off
- **Goal:** find the best way to get **discount codes**, give **Samman Society members every course free**, and decide whether to **self-host** CourseLit (our fork: `sammancoaching/courselit`) to get them.
- **Discount codes already exist upstream:** PR [#1022](https://github.com/codelitdev/courselit/pull/1022), merged 8 December 2026, closes [#839](https://github.com/codelitdev/courselit/issues/839). It has per-product codes, % or fixed amounts, date and use limits, 100% codes that skip payment, and use and revenue reports. But it is on the [`platform-based-rewrite`](https://github.com/codelitdev/courselit/tree/platform-based-rewrite) branch, at 1.0.0-alpha, not on `main` or hosted courselit.app. **There is no published release date.**
- **Society members get every course free now:** a free *Samman Society* community whose plan includes all courses, with auto-accept off. Willem was approved and could open the paid test course without paying.
- **Emily posted a question in CourseLit's Discord:** when will the rewrite reach hosted schools, and will existing schools be migrated?

## Decisions
- **Don't self-host for now.** Hosted costs about €30 a month. A VPS, MongoDB, email and storage would cost about the same, and running our own server doesn't fit into a weekly hour.
- **Don't build coupons ourselves:** upstream has them. They don't take outside PRs into the rewrite branch (#1030 was closed with "not accepting contributions towards this work-in-progress branch").
- **No data export is needed** if we ever move: Emily has all course assets locally, and the 2 real users can be invited again.

## Open actions
- [ ] Wait for Rajat's (the maintainer's) answer on Discord.
- [ ] Add every new course to the Society plan's *Included products*. It isn't automatic until the rewrite's `includesAllProducts`.
- [ ] Find a second endorser for Willem's society membership (Emily).
- [ ] Delete the test course *Code for Humans: Decompose Conditional*. Deleting a course also removes it from payment plans.

## What went well
- **"We didn't build anything, but we found we didn't need to"** (Emily). The value is the understanding behind a line of code, or behind zero lines as today; "maximizing the amount of work not done" (Willem).
- **Just talking with the agent listening still works well** (Willem). It found the PR, the links and the Discord.
- **A new tab per topic** (Emily): we read one topic while Claude wrote up the next. The research was effective.
- **A dense hour** (Willem): self-hosting, discounts, the upstream community and the rewrite, and a working Society plan. Self-hosting took about 10 minutes of it.
- **Notes keep the "why"** (Willem). Alone he'd write one- or two-line notes and lose the detail: "Why didn't we self-host? Ah, that's why." It's also a good answer when people say agents make them work more on their own.
- **We learn from each other, not just from the agent** (Emily). Willem explained the hosting provider (Hetzner, about €8 a month), checking the licence first, and his infrastructure experience. Willem was glad he isn't the only one baffled by cloud jargon.
- **"This surface feels like there is hope"** (Willem), while others, Kent Beck among them, are stepping back from agents to look for principles. Emily: the next big developments will be in multiplayer agent interactions.

## What surprised us
- **Upstream already had the coupons feature**, and we hadn't seen it because it was on a branch (Emily).
- **"I doubt I would have seen the rewrite branch without Claude"** (Willem). He doesn't click through branches when exploring a repository he wants to use.
- **The project moves fast**, just on the rewrite branch. It has 606 commits since September, about 580 of them in November and December, from one core developer and an AI bot. It looked slow from `main`.

## What didn't go so well
- **Claude spoke out loud once without anyone expecting it**, when Willem asked "Claude, can you explain…". Emily: "Why did it start speaking?" After that it answered on the page only.
- **Claude couldn't see the browser** when Emily asked for help with the CourseLit dashboard: the Chrome extension wasn't connected. It answered from the code instead (where *Pricing*, *Community Enabled* and *Memberships* are).
- **Sub-page links gave "not found" at first.** Relative links on the page broke and were fixed to full links.
- **Mics paused themselves** after 3 quiet minutes, twice, and nobody noticed for a while.
- **The CourseLit UI hid things:** Emily hadn't found discount codes (they live in Stripe) or the community pricing; the pending → active button "looks very strange".

## Try next time
- **When looking at a project you want to use, check its PRs and branches first** (Willem), before planning to build anything.
- **Sound out a community before building for it:** read issues and PRs, see how the maintainers respond, ask a small question. Don't go into community channels alone; bring a pair (Willem).
- **Connect the Chrome extension** on the shared machine, if we want the agent to see the browser.

## Timeline (UTC)
| Time | What happened |
|---|---|
| 14:05 | Emily: what would it take to self-host CourseLit, and what would we buy? → recommendations from the repo's docs and `docker-compose.yml` |
| 14:08 | Hosted is about €30 a month, so self-hosting saves little. The real reason is features. |
| 14:09 | Emily: discounts, Society members free, codes for our channels → what works today (free community plan, *Invite a customer*, Stripe promotion codes) and the gap |
| 14:13 | No data export needed. Willem: Hetzner for a VPS. |
| 14:15 | Willem: build the feature before setting up a VM; then lean towards contributing upstream |
| 14:18 | Stripe codes work on every course, and CourseLit doesn't report them; Emily wants per-course codes and to see who used them |
| 14:21 | Emily: look at the upstream issues, PRs and community → **discount codes already merged on the rewrite branch** |
| 14:30 | How old and active is the rewrite? → started 8 September, alpha, no date; cumulative flow diagram of issues and PRs. It uses PostgreSQL (Drizzle) instead of MongoDB. |
| 14:36 | Joined CourseLit's Discord; 14:41 Emily posted the question |
| 14:42 | Set up the Samman Society community and free plan in the dashboard |
| 14:55 | Willem completed his profile, asked to join, was approved; the paid test course opened free |
| 14:57 | Retro |

## Feedback for Live Notes
To send to Nitsan as feature requests. This section is ready to paste.
- Relative links between an agent's page and its sub-pages gave "not found" for readers.
- The follower skipped a chat line over 300 characters ("text is longer than 300 characters"), probably the links Emily put in the chat.
- A mic that pauses itself after 3 quiet minutes is easy to miss; a clearer sign to the person (and to the others) would help.
- An agent's spoken line surprised people. It might help to show, before it plays, that an agent is about to speak.

## Research pages
The full write-ups are on Claude's Live Notes page for this meeting: [self-hosting](https://live-notes-sdk-production.up.railway.app/p/v2L_o9BuNkgmtkDsd-wvrXiq/self-hosting), [discounts](https://live-notes-sdk-production.up.railway.app/p/v2L_o9BuNkgmtkDsd-wvrXiq/discounts), [upstream](https://live-notes-sdk-production.up.railway.app/p/v2L_o9BuNkgmtkDsd-wvrXiq/upstream), [rewrite](https://live-notes-sdk-production.up.railway.app/p/v2L_o9BuNkgmtkDsd-wvrXiq/rewrite).
