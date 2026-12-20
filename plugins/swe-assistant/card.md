Deciding what to build
- Unclear or ambiguous ask: what is the problem, stated with no solution in it, and who decides? → technical-design-process
- Writing an ADR, RFC or design doc: which option did you reject and why, and what are you unsure of? → design-doc
- Rewrite, fork or bypassing a standard: is the new way 10x better, or just what you would have built? → change-discipline
- New language, framework, database or platform: can you list the ways it will let you down? → choose-boring-technology
- Sizing, splitting or ordering work: what is the smallest slice that ships, and what is the estimate a forecast of? → agile-planning

Structure and contracts
- New abstraction, layer or boundary: who pays for this complexity, and is there a second real caller today? → managing-complexity
- API with callers: is this change additive, and what breaks for a client that deploys later than you? → evolvable-apis
- Schema, migration or backfill: who else reads this data, and can each step roll back on its own? → evolvable-data
- New or upgraded dependency: what does it pull in, who maintains it, and how will you upgrade it? → dependency-management
- New setting or config: does it need to be config at all, what is the default, and is it validated at startup? → configuration
- Touching untested or unfamiliar code: which test pins today's behaviour before you change it? → changing-legacy-code
- "Clean this up first": is the team paying interest on this now, or is it just not your style? → technical-debt
- Frustration at messy code: what change in requirements produced this, rather than who? → software-entropy

Code that holds up
- Any code path that can fail: does it fail loudly at the boundary, and is the resource cleaned up? → defensive-programming
- Input from outside (users, requests, files, third parties): is it rejected at the door, as narrowly as possible? → input-validation
- Call that can fail transiently: is the failure retryable, with backoff, jitter and a cap? → retry-and-backoff
- Webhook, queue handler, payment or anything retried: what happens when this runs twice? → idempotency
- Deciding what to test: which failure would hurt most, and does a test catch it? → writing-tests
- Reaching for a mock: is the mock hiding coupling you could remove instead? → mocking
- Flaky test: which source of non-determinism is it (time, order, network, shared state)? → test-determinism

Shipping
- Build or packaging: does the same source produce the same versioned artifact twice? → build-and-package
- Cutting a release: is the version immutable, and what will users read to learn what changed? → release-hygiene
- Deploying: is it automated, atomic, and independent of any other deploy happening first? → deployment-discipline
- Exposing a change to users: how narrow can it start, what signal says healthy, and how do you back out? → progressive-rollout
- Commit or pull request: can a reviewer follow the thinking from the history and description alone? → commit-and-pr-hygiene
- Reviewing or being reviewed: correctness, security and maintainability before style; the code, not the person → code-review

Running it
- Production is broken now: mitigate first, communicate, pull people in; root cause later → incident-response
- Holding the pager: acknowledge fast, prioritise by impact, write it down → on-call-shift
- Adding logs: would this line help someone with no context at 2am, and is it safe to log? → logging
- Choosing a metric: which question must it answer, and is the type (counter, gauge, histogram) right for it? → metrics
- Calls across services: is trace context propagated on every hop? → tracing
- Admin or recovery tool: what does the operator need at 2am, and what stops a destructive mistake? → operational-tools

Interfaces
- Any screen, form, flow or notification: can the person do the main thing first, and was the flow sketched before built? → interface-decisions
- Too much on a screen, page or alert set: what are you willing to let recede so one thing stands out? → rationing-attention
- Button, error, empty state or message text: does it say what happened and what to do next, in the user's words? → interface-copy
- Contested direction (minimal or rich, familiar or new): what about this situation decides it? → interface-tradeoffs
- Default, consent, cancellation or urgency: would the user choose this if they noticed it? → design-ethics
- README, quickstart or setup steps: could someone with no context succeed by pasting each step in order? → first-run-experience

People and growth
- Stuck and unsure whether to ask: tried first, timeboxed, then ask with what you tried → asking-for-help
- 1:1, status update, OKRs or self-review: what does the manager not know yet that they need to? → working-with-managers
- Standup, demo or retro: which single question is this meeting for? → team-rituals
- "Poke holes in this" or "quiz me": make the user explain it and defend it; do not explain for them → stress-test-understanding
- Self-doubt or overconfidence: what is the evidence, apart from the feeling? → growth-obstacles
- Reflecting on progress or what to learn next: which of knowledge, execution, communication, leadership is weakest? → growth-self-check
- Learning a codebase, tool or domain: learn by doing and experimenting, not only reading → learning-toolkit
- First weeks on a team: understand the system and the people before trying to impress → new-team-onboarding
- A few weeks in: small contributions often, with feedback, beat one big one late → ramp-up-playbook
- Owning a first feature end to end: what is in and what is out, on paper, before starting? → contributor-playbook
- Taking on production responsibility: you do not understand code until you have operated it → operator-playbook
- Driving a project: think about the system, not only your code in it → owner-playbook
