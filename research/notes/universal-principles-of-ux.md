# Reading notes — *Universal Principles of UX* (Pereyra, 2023)

Working notes taken while reading. **Not a skill, and not a source of truth.** These accumulate so that the reading compounds — the point is to spot clusters and collisions early enough to build well, rather than reconstructing principle 4 from memory when we reach principle 40.

**Book:** Irene Pereyra, *Universal Principles of UX: 100 Timeless Strategies to Create Positive Interactions between People and Technology*. Rockport Publishers, March 2023. Volume 4, Rockport Universal series. ISBN 9780760378045.

**Structure:** 100 principles across four sections — **Consider · Empathize · Define · Validate** — each on a two-page spread.

**Reading plan:** *Empathize* and *Define* properly first (they map onto research-led product work); *Consider* and *Validate* skimmed and used as lookup. Notes here follow the order actually read, not the book's order.

---

## How to use this file

Each entry records four things:

- **What it says** — the principle, compressed. Paraphrase, never reproduced.
- **Collides with** — which existing skill it overlaps, extends, or contradicts.
- **Verdict** — one of:
  - `fold` — refines an existing skill; note which and how
  - `cluster` — belongs with other principles in a future skill; name the cluster
  - `context` — useful background, not skill material
  - `skip` — doesn't apply here
- **Open question** — anything unresolved, if there is one.

**Scope — decided.** Interface and experience design is treated as *within* software engineering, not adjacent to it; see [`docs/LIMITATIONS.md`](../../docs/LIMITATIONS.md) Section 8. A `fold` verdict is therefore actionable rather than conditional. The narrower limit still holds: design as a discipline — brand systems, visual identity, design as a career — remains out of scope. The test for any entry here is whether an engineer owning a user-facing outcome would need it.

**Build rule:** no skill gets built from a single principle. Candidates are assembled at section boundaries, once a cluster is visible.

---

## Consider

### 1. The user comes first

**What it says.** Keep the user at the centre so that decisions aren't driven by a stakeholder's personal opinion or a designer's assumption. Three questions open every project:

- **Who is it for?** — the audience
- **Why will they use it?** — the goal
- **How will they use it?** — the context of use

Requires no method, only the dedication to do it: listen more, talk less, ask better questions, stay curious, be empathetic.

**Collides with.** [`technical-design-process`](../../plugins/swe-assistant/skills/technical-design-process/SKILL.md), Step 3 (*Define the problem*). Same phase, same instinct — ask, restate, don't design before you understand.

**The gap it exposes.** The existing skill treats stakeholders as a source of *imperfect information*: it warns that "stakeholders describe symptoms and preferred solutions, not root problems." That's a claim about **accuracy**.

Pereyra's principle is about **authority** — whose view prevails when the user's need and the stakeholder's preference diverge. The skill never separates the two parties, and so has no answer for that conflict. Two distinct failure modes; only the first is currently covered.

**Also worth noting:** of the three questions, *context of use* is the one engineers skip. Who and why get asked, often badly. How-will-they-actually-use-it usually gets assumed, and it's the only one of the three that can't be answered from a meeting room.

**Verdict:** `fold` — a refinement to `technical-design-process` Step 3, not a new skill. Add the user/stakeholder distinction, and promote *context of use* to an explicit question rather than leaving it implied. Hold until the section is done in case it clusters with later principles on research.

**Open question.** The skill's Step 3 already routes stakeholder disagreement to *"if there's more than one problem, establish priority."* Does the user-versus-stakeholder conflict want the same treatment, or is it a different move — escalation rather than prioritisation?

---

### 2. Work on UX and UI simultaneously

**What it says.** Enters the UX-versus-UI debate: whether one person can or should do both, and how much foundational UX must be finished before visual work starts. UX is the blueprint — needs, wants, behaviours, contexts. Making the thing usable and digestible is complementary work, not a later phase. Done separately the two fall out of balance and the product ends up feeling either uncomfortable or illogical. The two should run together across the whole experience so that all effort moves in the same direction, producing something both usable and attractive.

**Collides with.** Three things at once:

1. **Advice given in this project two messages before this entry** — "principles before patterns; Pereyra first, Tidwell when you're laying out screens." That is a sequencing recommendation and this principle argues against sequencing. Partial hit: the advice was about which book builds judgment first, not about phase order in the work. Revision it does force — keep Tidwell within reach from the start as a lookup while sketching, rather than shelving it until some UX phase completes.
2. [`technical-design-process`](../../plugins/swe-assistant/skills/technical-design-process/SKILL.md) — the spiral framing (alternate solitary and collaborative work rather than running phases in sequence), and Step 5's *prototype in parallel with review, don't wait for approval*.
3. [`agile-planning`](../../plugins/swe-assistant/skills/agile-planning/SKILL.md) — the manifesto's *responding to change over following a plan*, and the anti-waterfall posture generally.

**The rationale gap.** The book justifies simultaneity by **coordination** — keeping two people's work pointed the same way. That argument does not apply to a solo builder doing both roles. A stronger rationale survives the solo case and the book does not lead with it:

> Visual constraints reveal flow problems and flow constraints reveal visual ones. You discover that a screen cannot hold the step you designed only when you try to lay it out. Concurrency makes that discovery cheap; sequencing turns it into rework.

That is the version worth carrying into a skill, because it holds whether the work is split across people or not.

**Emerging pattern — worth tracking.** Three unrelated sources now make structurally the same argument: the design spiral (Riccomini & Ryaboy, Ch. 10), the Agile Manifesto's anti-waterfall framing, and this principle. **Strict phase-gating is the recurring failure mode; the fix is always alternation.** If a UX skill eventually gets built, this may be its spine rather than a supporting point. Flagging at principle 2 so the pattern is visible if later principles reinforce it.

**Verdict:** `cluster` — process-shape cluster, provisionally with principle 1 and whatever else in *Consider* concerns how the work is sequenced. Not a standalone fold: as written it is a design-team-structure norm, and the repository's existing skills already make the anti-phase-gating argument in their own domains. What is genuinely new is the cheap-discovery rationale above.

**Open question.** If phase-gating keeps recurring as the failure mode across sources, is the right eventual artifact a UX skill at all — or a domain-agnostic one about alternation, which the existing skills would then reference? Hold until the section is finished.

---

### 3. UI makes or breaks usability

**What it says.** A product is first and foremost measured by how usable it is. Usability is commonly assumed to be UX's problem to solve, but the UI is what end users actually touch — so layout, typography, information hierarchy, interactions, accessibility, and information density are UI decisions, and they are what make or break usability. Usability is also frequently confused with user experience and with ease of use. It has to be held in view across the entire process, from wireframes through to the final interface.

**Collides with.**

- [`managing-complexity`](../../plugins/swe-assistant/skills/managing-complexity/SKILL.md) — the *principle of least astonishment* callout and the *implicit knowledge* material are usability principles applied to code interfaces.
- [`evolvable-apis`](../../plugins/swe-assistant/skills/evolvable-apis/SKILL.md) — *sensible defaults make a large API feel small* is an information-density move, one of the six responsibilities this principle assigns to UI.
- [`operational-tools`](../../plugins/swe-assistant/skills/operational-tools/SKILL.md) — designing tools an operator can actually use.
- [`design-doc`](../../plugins/swe-assistant/skills/design-doc/SKILL.md) — the *UI/UX Changes* subsection of the template, which currently gets one short paragraph.

**Observation: the repository has usability ideas throughout and no name for them.** Least astonishment, implicit knowledge, defaults that shrink a surface, writing for the operator reading at 3am — these are all usability, distributed across skills that never use the word. The concept is missing, not the practice. If a skill is eventually built here, its contribution may be less about importing new material than about naming what is already present and connecting it.

**Tension with a decision taken outside this file.** Accessibility is listed here as a **UI responsibility**, sitting alongside layout and typography. This project recently moved accessibility references out to a separate context on the grounds that the skill set should not become accessibility-centred — a decision about emphasis and location rather than a denial that it is part of the work. The tension is mild but real: **a UI skill built from this source that omitted accessibility would misrepresent the source.** Recording it now so it is not discovered at build time.

**Cluster forming.** Principles 2 and 3 make one argument between them: principle 2 says do not sequence UX before UI; principle 3 says UI is where usability is actually won or lost. Together: **the visual layer is not decoration downstream of the real thinking.** That is a sharper thesis than "consider the user" and is currently the strongest candidate for what a *Consider*-derived skill would be about.

**Verdict:** `cluster` — with principle 2, under a provisional heading of *UI is not downstream*. Possible secondary fold into `design-doc`, whose *UI/UX Changes* template section would deserve more weight if this principle is taken seriously.

**Open question — check the page.** The principle asserts that usability is confused with *user experience* and with *ease of use*, but the paraphrase captured here does not include the distinction she draws between them. That distinction is load-bearing for the rest of the section. Confirm from the book before building on it.

---

### 4. Always surpass expectations

**What it says.** Look for the extra that makes an interaction memorable, which requires approaching the problem from an unfamiliar angle. A product must work first — but given how many apps exist, usable-and-forgettable is not enough. Two things produce a memorable, positive experience: features people do not expect (pinch-to-zoom at the 2007 Apple event), and getting people into a **state of flow** — Csikszentmihalyi, on complete immersion, and on involvement and focus making an activity more engaging.

**The reading that matters.** *"Features people won't expect"* does **not** mean features nobody needs. It means **unexpected solutions to needs people genuinely have**. Pinch-to-zoom did not arrive from nowhere: the need — zoom precisely and quickly on a small screen — was well established, and the existing answers were +/- buttons, double-tap, and scrollbars. What was surprising was the *solution*, not the problem.

That distinction settles two apparent conflicts:

- **No conflict with YAGNI.** [`managing-complexity`](../../plugins/swe-assistant/skills/managing-complexity/SKILL.md) warns against *features nobody asked for* — speculative **problems**. This principle concerns non-obvious **solutions** to real problems. Different objects; the trap and the principle do not touch.
- **No conflict with principle 1.** Both make the same move: do not stop at what the user literally said. Principle 1 says do not let assumption override need. Principle 4 says do not mistake a stated request for the underlying need. Same target, approached from opposite sides.

*(An earlier version of this entry read the principle as licensing speculative features and logged it as read-critically. That was a misreading, corrected here.)*

**Collides with — and this is the strong one.** [`technical-design-process`](../../plugins/swe-assistant/skills/technical-design-process/SKILL.md), Step 3:

> *"Ask stakeholders what **they** perceive the problem to be. Not what solution they want — what problem they think exists."* … *"note when the answer is actually a solution, and gently ask what it would fix."*

That is the same discipline, stated for engineering problems rather than interface ones. **Pereyra is not in tension with the repository here — she is the design-side statement of something it already holds.** The existing skill stops at *find the real problem*; this principle continues to *and the best solution to it may not be the one anyone described*. That continuation is the addition.

**The flow half.** Csikszentmihalyi's flow is genuine research (*Flow: The Psychology of Optimal Experience*, 1990) and points the same direction as principle 3 — eliminating distraction is a **subtractive** usability move. Not currently in [`READING-LIST.md`](../READING-LIST.md); add only if flow becomes load-bearing in a skill, per the standing rule against aspirational citation.

**One narrow constraint worth carrying.** In high-stakes, low-attention contexts — care, medical, emergency, financial — **unfamiliarity has a cost that consumer contexts do not pay**. A genuinely better solution that is unfamiliar to a stressed or hurried user still has to be learnable at the moment of use. This is a constraint on how an innovative solution is introduced, not an argument against innovating. Pereyra's practice is consumer work, so the constraint is not visible in the source and would need adding.

**Verdict:** `fold` — into `technical-design-process` Step 3, extending *find the real problem* with *and the obvious solution to it may not be the best one*. Also `cluster` on the flow material, which belongs with principles 2 and 3 under *UI is not downstream*.

**Open question.** Where does the search for a non-obvious solution actually happen in the existing process? Step 4 (*do your research*) and Step 5 (*conduct experiments*) are the plausible homes — prior art and prototyping are how you find solutions nobody described. If so, the fold may be a cross-reference rather than new text.

### 5. Design is not neutral

**What it says.** Draws on Harry Brignull's **dark patterns** / **deceptive patterns**, with emphasis on the less obvious cases — the slippery-slope and insidious ones rather than the flagrant. Since UI/UX design has no ethics code, the field depends on individual designers making the right moral call. Designs that deliberately hide true costs, trick people into decisions, or misrepresent information make their designer part of the problem. If you designed it, you are responsible for it.

**Correction to an earlier version of this entry.** A previous draft cited **EU DSA Article 25**, **FTC** enforcement, and **Canada's Bill C-27** as though all three bore on the maintainer's situation. Two do not apply and one is not law:

- **Bill C-27 died on the Order Paper in January 2025** when Parliament was prorogued; it never reached a vote, and the April 2025 election delayed reform further. Canada still operates under **PIPEDA**. Citing C-27 as binding was an error.
- **EU DSA Article 25** governs EU platforms; **FTC** action governs US commerce. Neither reaches an Ontario care marketplace serving Ontario users.

They remain useful as evidence that regulators internationally are converging on deceptive design as a legal rather than merely ethical matter — but as **context**, not as authority.

**What actually applies in Ontario today.** The local position is stronger than the foreign one:

- **PIPEDA** — consent must not be obtained through deception, and organisations must not mislead or deceive individuals in connection with obtaining consent.
- **PHIPA** — for products handling personal health information, consent must be meaningful. Consent obtained through a deceptive interface is plausibly not valid consent, which converts a dark pattern from a moral failure into a compliance one.
- **The Office of the Privacy Commissioner is actively examining this.** A late-2024 OPC sweep reviewed **145 Canadian websites and apps** specifically for deceptive design patterns. In November 2024 the federal, provincial and territorial Information and Privacy Commissioners issued a **joint resolution** urging organisations to avoid designs that influence, manipulate, or coerce users into decisions against their privacy interests.
- **OPC guidance on meaningful consent** is not binding law, but states regulator expectations and is relied on in investigations.

**On professional codes — a correction of emphasis.** An earlier draft treated the [ACM Code of Ethics](https://www.acm.org/code-of-ethics) as giving engineers solid ground that designers lack. That overstated it. The ACM Code is **voluntary and unenforceable**: membership is optional, there is no licensure for software engineers in most jurisdictions, and no disciplinary consequence follows a violation. Contrast a P.Eng in Ontario, governed by the *Professional Engineers Act* with a protected title and a real regulator — which most software engineers are not. **Nobody takes a vow leaving a computer science programme.**

The Code's clauses — **1.2 Avoid harm**, **1.3 Be honest and trustworthy** — remain worth knowing, but their value is **rhetorical rather than enforceable**. They help frame an argument; they do not settle one. The regulatory position does more work.

**On the designer/engineer split.** The earlier draft leaned on a distinction between the two that does not hold and that undercuts [`docs/LIMITATIONS.md`](../../docs/LIMITATIONS.md) Section 8. Designers are engineers and engineers are designers; the person who ships the interface owns its consequences regardless of job title.

**Collides with — and exposes a hole.** The repository has essentially no professional-ethics content. Nearest neighbours are oblique: [`input-validation`](../../plugins/swe-assistant/skills/input-validation/SKILL.md) (security, not ethics), [`incident-response`](../../plugins/swe-assistant/skills/incident-response/SKILL.md) (blameless postmortems — an ethical stance toward colleagues, not users), [`change-discipline`](../../plugins/swe-assistant/skills/change-discipline/SKILL.md) (judgment without an ethical dimension). Now recorded in `LIMITATIONS.md` Section 7.

**Verdict:** `fold` plus documentation fix (done), and the strongest standalone skill candidate in the section.

The situation is well-shaped for this repository: *"I have been asked to pre-check this box"*, *"make the cancel flow harder"*, *"default this to opt-in"*. A real recurring moment with a decision inside it.

**Design note for the eventual skill — from the maintainer.** It should be able to **raise the concern unprompted** when a design under discussion looks ethically off, not only answer when asked. That is [`docs/METHODOLOGY.md`](../../docs/METHODOLOGY.md) Section 10.7 (surface what the user cannot see) applied to ethics, and it is arguably the highest-value application of that clause anywhere in the skill set — an engineer mid-implementation is exactly the person who will not think to ask.

**Open questions.**

- Teach Brignull's taxonomy (confirmshaming, roach motel, sneak into basket), or teach the test that catches novel patterns? The repository's standing preference is the test.
- Is this UX, or engineering ethics surfacing in interfaces? **Maintainer's answer: both.** It therefore does not need to wait for the *Consider* section to finish.
- Jurisdiction is a live problem for a skill meant to be portable. The Ontario position above is specific to one maintainer. A general skill would need to teach *find your regulator's position* rather than assert any particular one.

### 6. Words matter

**What it says.** Writing is the highest-return skill to invest in for UX. Good copy evokes emotion while removing ambiguity, and its absence is felt sharply. People do read on the web — differently: more task-oriented and goal-focused than in print, and expecting something closer to conversation because they can go back and forth with the system. Make copy digestible: simplify language, label content, keep it bite-sized, avoid burying links inside long paragraphs, make it scannable, use lists. Address users as **"you"** — it makes the copy about their goals rather than about the product. Edit ruthlessly at sentence and paragraph level, cutting to exactly what needs saying. Then **read it aloud**; if it sounds robotic, it is not finished.

**Strong cross-source convergence — the headline.** The read-aloud test is Paul Graham's, near-verbatim, from *Write Like You Talk* — already in [`READING-LIST.md`](../READING-LIST.md) and already cited in [`design-doc`](../../plugins/swe-assistant/skills/design-doc/SKILL.md). Graham derives it for essays; Pereyra derives it for interface copy. **Two independent sources, different surfaces, identical diagnostic.** Convergence of that kind usually indicates the test is load-bearing rather than a stylistic preference, and it is the strongest evidence so far that the writing material in this repository generalises beyond documents.

**Her central claim is better than her argument for it.** *"The best skill to invest in for UX is writing"* sounds like hyperbole until one notices that **most of an interface is words** — labels, buttons, errors, empty states, confirmations, permission prompts. The visual layer that receives most attention is frequently a container for text. She asserts the claim without making that observation, which is the thing that actually justifies it.

**Collides with — four skills and no owner.** The repository holds this discipline in pieces:

- [`design-doc`](../../plugins/swe-assistant/skills/design-doc/SKILL.md) — the *learn to write* material: write clearly, reread from the audience's perspective, be concise, edit others' work to improve your own. Cites Strunk & White, Zinsser, and both Graham essays.
- [`commit-and-pr-hygiene`](../../plugins/swe-assistant/skills/commit-and-pr-hygiene/SKILL.md) — Beams' seven rules.
- [`logging`](../../plugins/swe-assistant/skills/logging/SKILL.md) — what a human reads under pressure at 3am.
- [`working-with-managers`](../../plugins/swe-assistant/skills/working-with-managers/SKILL.md) — short PPP bullets.

Four surfaces, one discipline, no skill that owns it. Interface copy would be a fifth. **Possible future consolidation:** a writing skill that these reference, rather than each carrying a fragment. Not yet justified — recorded so the pattern is visible if a sixth surface appears.

**A tension the principle does not address.** *"Evoke emotion while simultaneously removing all ambiguity"* treats as free something that is a trade. Evocative copy tends loose; unambiguous copy tends dry. Warmth and precision can coexist, but not without effort, and the principle does not say which yields when they conflict.

In high-stakes, low-attention contexts the resolution is clear: **precision wins, and warmth is a constraint on how precision is expressed rather than a competing goal.** An attendant confirming a shift or a person granting consent to share health information needs to be certain what they are agreeing to. That resolution is not in the source and would need adding to anything built from it.

**Meets the accessibility thread.** Plain language is among the central recommendations of W3C COGA (*Making Content Usable for People with Cognitive and Learning Disabilities*). This principle and the cognitive-accessibility material reach the same practices from different directions — simplify, chunk, scan, avoid burying meaning in prose. Worth noting because it means plain-language work serves two masters at once, which is a good argument when justifying the effort.

**Verdict:** `fold`. Two candidates:

1. **Extend `design-doc`'s writing section** to note that the read-aloud test and the concision discipline apply to interface copy as well as documents — cheap, and true today.
2. **Hold as the anchor** for an eventual consolidated writing skill, if the four-surfaces-no-owner pattern is judged worth resolving.

**Open question.** Is *"words are most of the interface"* an observation worth putting in front of an engineer explicitly? It is the kind of thing that sounds obvious once stated and is routinely ignored in practice — engineers reach for layout and component choices when the error message is what is actually failing the user.

### 7. Visual metaphors communicate the fastest

**What it says.** A good visual metaphor creates new meaning out of **mental models** — "the lens of our mind" — and lets an audience relate quickly by drawing on symbolism they already hold. Illustrated by Google Japan's interactive memorial after the 2011 tsunami, which let people leave messages in their own language, built around the cherry blossom. A short principle in the book.

**The durable part is the mechanism, not the medium.** *Visual metaphor* is one delivery vehicle; **borrowing an existing mental model rather than asking someone to construct a new one** is the general move, and this repository already runs on it:

- [`managing-complexity`](../../plugins/swe-assistant/skills/managing-complexity/SKILL.md) argues that domain-aligned boundaries are the rare structural move that reduces dependency *without* a matching obscurity cost — and the stated reason is that the boundary matches a model people already carry. Same mechanism.
- The **principle of least astonishment** in the same skill is the same idea stated as a constraint: expectation comes from a model already held.
- *Naming that carries meaning* is listed there as an obscurity lever.

**The engineer's highest-frequency application is naming, not iconography.** Classes, endpoints, tables, error vocabulary. A good name borrows a model the reader has; a poor one forces them to build one. [*Elements of Clojure*](../READING-LIST.md) (Tellman), already on the reading list, is substantially about this.

**Two failure modes the principle omits.**

- **Metaphors leak, then expire.** The save icon is a floppy disk most users have never handled. A metaphor that stops matching reality does not degrade gracefully — it misleads, because users continue to trust the model it implied.
- **Metaphors are culturally located.** The cherry blossom works *because* it is culturally specific; that specificity is the reason the example succeeds. The same move fails outside its context. For a product serving a linguistically and culturally diverse population, this is a live constraint rather than a footnote.

**Pattern in the source — recording once, properly.** Principle 4's exemplar was Apple's pinch-to-zoom; principle 7's is a Google memorial experience. Both are consumer showcase work: expressive, well-resourced, emotionally driven. Pereyra's practice is consumer design (Google, Nickelodeon, FOX, Red Bull, Balenciaga), and it shapes which examples the book treats as exemplary.

**This is not a criticism of the book — it is a known transfer condition.** Anything built from this source for operational, high-stakes, or accessibility-sensitive software needs the examples re-derived rather than borrowed. Flagged here so later entries can reference this note instead of rediscovering it.

**Verdict:** `cluster` — with the *UI is not downstream* group, as further support that the visual layer carries genuine communicative weight. **Thin, and recorded as such:** the mechanism is already covered by `managing-complexity`, and the new contribution — apply it to visual symbol choice — is narrow. Not every principle in a hundred is load-bearing, and noting that is more useful than manufacturing depth.

**Open question.** Do the two omitted failure modes belong to this principle or to a later one? A book with a hundred entries may well cover metaphor decay elsewhere. Worth checking before adding them as original contributions.

### 8. Attractive products are more usable

**What it says.** The **aesthetic-usability effect**, from Kurosu and Kashimura (1995). People do not judge usability by how usable an interface actually is — they judge it by how it looks. We are biased toward believing attractive products work better even when they do not, and when they fail we continue to find them attractive and forgive their usability problems. Forgiveness has a limit: if something genuinely does not work, beauty will not save it.

**The evidence is unusually strong for a design claim — worth stating precisely.**

- **Kurosu & Kashimura (1995)**, Hitachi Design Center: 26 ATM interface variations, 252 participants. *Apparent* usability correlated more strongly with aesthetic properties (layout symmetry, colour harmony) than with *inherent* usability measured by task-completion efficiency.
- **Tractinsky (1997)** attempted to break it. He obtained the original layouts, translated them from Japanese to Hebrew, and imposed tighter methodological controls, expecting the effect to be culturally specific. It replicated — and the correlation was **stronger** in Israel than in Japan.
- **Tractinsky, Katz & Ikar (2000)**: r > 0.9 between pre-use and post-use perceptions, with aesthetics driving usability judgments **irrespective of performance outcomes**.

A replication designed to fail that did not is about as good as evidence gets in this literature. Note the object throughout: the effect concerns **perceived** usability. Attractive interfaces are not easier to operate; they are believed to be.

**The implication the book does not draw — a measurement hazard.** If aesthetics drives perceived usability independently of performance, then **usability testing conducted on an attractive prototype systematically under-reports problems**. Participants rate a polished mockup as easier than an equivalent ugly one, and forgive friction they would otherwise report.

This lands squarely on [`technical-design-process`](../../plugins/swe-assistant/skills/technical-design-process/SKILL.md) **Step 5**, which currently says *"circulate the prototype — a running thing generates real feedback, a description generates polite nods."* That is true and incomplete: **the more polished the artifact, the more the feedback flatters it.** For research-led work this is not a subtlety, it is a validity threat to the primary instrument.

Practical consequences worth carrying into a fold:

- Test flows on deliberately low-fidelity artifacts when the question is *does this work*, and save polish for when the question is *does this appeal*.
- Treat "users liked it" from a high-fidelity prototype as weak evidence of usability.
- Watch for the inverse error too: an ugly prototype may be rated harshly for reasons unrelated to the flow being tested.

**Connects two principles the book leaves unconnected.** Principle 5 established that design is not neutral. Principle 8 establishes that beauty buys forgiveness. Together: **beauty can purchase forgiveness a product has not earned**, suppressing complaints about something that genuinely underserves people. Pereyra notes forgiveness has limits without observing that this is adjacent to the deceptive-design territory of principle 5. The link is worth making explicitly in anything built from either.

**Transfer condition** (see the note at principle 7). For consequence-bearing software, forgiveness is the wrong currency. If a worker misses a shift because a screen was confusing, goodwill toward the visual design does not undo the missed shift. The effect operates on **satisfaction**; care, medical, and financial software are judged on **outcomes**. The principle remains true there — it simply stops being something to rely on and becomes something to control for.

**Verdict:** `fold` into `technical-design-process` Step 5, as a validity caution on prototype feedback. This is the most immediately actionable entry in the section so far, because it changes how research is run rather than how an interface is drawn. Secondary `cluster` link to *UI is not downstream* — the effect is further evidence that visual quality does real work.

**Open question.** The literature includes work on boundary conditions for the effect (task complexity appears to moderate it). If a skill is built on this, is the honest statement *"aesthetics biases perceived usability"* or the narrower *"aesthetics biases perceived usability under conditions X"*? Worth checking before asserting the general form.

### 9. People remember the unusual

**What it says.** Follows Raymond Loewy's **MAYA** — *Most Advanced Yet Acceptable*: to sell something new make it familiar, and to sell something familiar make it surprising. Also invokes the **Von Restorff effect** (the isolation effect, von Restorff 1933): an item that stands out from a set is better remembered. Short and direct in the book.

**MAYA supplies the ceiling principle 4 lacked.** Principle 4 argued for surprising users with innovative solutions and set no upper bound. Loewy's formulation *is* the bound: advance to the edge of what people will accept, and stop there. **Acceptable is the constraint on advanced.** Read together, 4 and 9 are one principle — innovate, but only as far as the audience can follow.

**Self-correction.** The entry for principle 4 records a caveat presented as an addition to the source:

> *"In high-stakes, low-attention contexts, unfamiliarity has a cost that consumer contexts do not pay. A genuinely better solution that is unfamiliar to a stressed or hurried user still has to be learnable at the moment of use."*

That is **MAYA with a lower acceptability threshold**, not an original contribution. The book covers it three principles later. This is precisely the failure flagged at principle 7 — check whether the source handles something later before recording it as an addition. The observation stands; the attribution was wrong. What remains genuinely additive is only the narrower claim that **the acceptability threshold moves with stakes and attention**, which Loewy does not address.

**Von Restorff has a sharper engineering application than the book's framing.** The isolation effect is usually presented as a way to make things memorable. In this repository it already appears as a **failure mode**:

- [`logging`](../../plugins/swe-assistant/skills/logging/SKILL.md) — log levels exist so WARN and ERROR stand out from INFO. Von Restorff by design.
- [`operator-playbook`](../../plugins/swe-assistant/skills/operator-playbook/SKILL.md) — *"if an alert fires regularly and nobody acts on it, either fix it or delete it."* **Alert fatigue is the Von Restorff effect collapsing**: once everything is distinctive, nothing is.

**Tension with least astonishment, and its resolution.** Principle 3's territory says be predictable; Von Restorff says stand out. These are reconciled by **scarcity** — distinctiveness works only when rationed. The same rule appears in at least three unrelated places:

- Wood, Bruner & Ross on *marking critical features*: a tutor who marks every feature has marked none.
- [`docs/METHODOLOGY.md`](../../docs/METHODOLOGY.md) Section 10.7, capping proactive surfacing at one or two items ranked by consequence.
- Alert and log-level discipline, above.

**Emphasis is a budget, not a technique.** That formulation is worth keeping; it generalises well beyond interfaces and is the transferable content of this principle.

**Verdict:** `fold`, attached to the principle-4 fold rather than standing alone — MAYA becomes the ceiling clause on *the best solution may not be the one anyone described*. Secondary note for [`logging`](../../plugins/swe-assistant/skills/logging/SKILL.md) and [`operator-playbook`](../../plugins/swe-assistant/skills/operator-playbook/SKILL.md): both already teach rationed emphasis without naming the effect that explains why it works.

**Open question.** Does the acceptability threshold in MAYA vary by audience expertise as well as by stakes? A power user tolerates more novelty than a first-time user, which would make MAYA a per-segment judgment rather than a single product-wide setting. Not addressed in the source.

### 10. First and last items are remembered most

**What it says.** The **serial position effect**, from Hermann Ebbinghaus's experimental work on memory. Items at the beginning or end of a sequence are recalled more easily than those in the middle, which makes ordering a real design decision rather than an arbitrary one. Do not bury important things in the middle. Not everything can be equally important: decide what you want people to remember or do, and place it first or last. An interaction model should **deliberately allow users to forget** the less important parts so there is room for what matters.

**A sharpening the principle omits — the halves are not interchangeable.** The effect decomposes into two mechanisms:

- **Primacy** — early items receive more rehearsal and reach long-term memory. **Durable.**
- **Recency** — late items are still in working memory. **Fragile**; it collapses under delay or interference.

That yields a rule the book does not state: **if you want something remembered later, put it first. If you want it acted on now, put it last.** The distinction matters whenever there is a gap between reading and acting.

**Explains existing repository conventions rather than adding new ones.** This is the entry's main value — several established practices turn out to be the serial position effect applied without naming it:

- [`commit-and-pr-hygiene`](../../plugins/swe-assistant/skills/commit-and-pr-hygiene/SKILL.md) — Beams' subject line first. Primacy.
- [`design-doc`](../../plugins/swe-assistant/skills/design-doc/SKILL.md) — lead with the problem; the Introduction must stand alone because *"most readers will only read this section."* Primacy.
- **Skill descriptions** — situation first, routing and non-trigger clauses last, trigger phrases in between. Primacy and recency bracketing the least critical material, which is why trimming from the middle worked when all descriptions were brought under budget.
- [`working-with-managers`](../../plugins/swe-assistant/skills/working-with-managers/SKILL.md) — **PPP** places *Problems* last. Under recency that is the correct slot for the item requiring action this week. Whether deliberate or inherited, the format is well-formed.

**The non-obvious half: designing for forgetting.** Nearly all design advice concerns what to make memorable. The instruction to *let users forget* is subtractive, and it is the third independent arrival at that shape in this section — after flow's *eliminate distraction* (principle 4) and rationed emphasis (principle 9).

**Synthesis across 9 and 10:** *emphasis is a budget, and forgetting is how you fund it.* Something can only be made memorable if other things are permitted to be forgettable. This is the strongest cross-principle idea the section has produced.

**Verdict:** `cluster`, and it clarifies the section's shape — see below.

---

### 11. Less is more

**What it says.** Presented by the author as a cliché and openly controversial — *"there is no right or wrong here. Sometimes less is more and sometimes it's not."* Sourced to **Ludwig Mies van der Rohe**, who held that elegance does not derive from abundance and that restrained decoration has more impact than plentiful decoration. Supported by **John Sweller**: overloading memory raises the error rate. So less is more where an interface requires complicated tasks — while other parts of an interface may legitimately inspire, create wonder, and prompt action.

**The strongest link to this repository's own foundations so far.** Sweller is already cited in [`docs/THEORETICAL-FOUNDATIONS.md`](../../docs/THEORETICAL-FOUNDATIONS.md) Section 6, where cognitive load theory justifies the consistent skill body structure and the practice of surfacing only the situationally relevant skill. **This is the first UX principle resting on a source the project already holds as part of its own grounding** — which makes the transfer unusually well-supported.

**Sweller resolves the controversy the principle leaves open.** She cites him and then declines to adjudicate, but the framework adjudicates. Cognitive load is not one quantity:

- **Intrinsic** — the inherent difficulty of the task. Cannot be reduced without reducing the task.
- **Extraneous** — imposed by *presentation*. This is what "less is more" should target.
- **Germane** — the load that contributes to building understanding. Removing it is harmful.

**"Less is more" is therefore wrong as stated, which is precisely why it feels contested.** The defensible version: **reduce extraneous load, leave intrinsic alone, protect germane.** Undifferentiated minimalism strips germane load along with the rest, which is how a spare interface ends up incomprehensible. Anything built from this principle should carry the three-way distinction rather than the aphorism.

**The repository already applies this correctly without naming it.**

- [`evolvable-apis`](../../plugins/swe-assistant/skills/evolvable-apis/SKILL.md) — *sensible defaults make a large API feel small.* Defaults remove **presentation** burden while preserving capability. Extraneous load reduced, intrinsic untouched. Textbook.
- [`managing-complexity`](../../plugins/swe-assistant/skills/managing-complexity/SKILL.md) — *the most reliable way to keep code flexible is to have less of it*, with **Muntzing** as the procedure: remove a component, check whether it still works, restore the last one that broke it. **Less-is-more with a falsification test attached**, which is a substantial improvement on the aphorism and worth keeping as the model for how the principle should be operationalised.

**Her second half is a load budget by zone.** Reduce load where the task is demanding; permit richness where it is not. That is Cluster B extended from attention to cognitive capacity — the same budgeting logic applied to a different scarce resource.

**Verdict:** `cluster` into **Cluster B**, where it supplies the **theoretical spine**. The cluster's members — writing (6), rationed emphasis (9), serial position (10), and load management (11) — are four applications of one constraint, and Sweller names the constraint. Notably the repository already cites him for the same purpose in a completely different domain, which strengthens the case made in the section summary below that Cluster B is domain-agnostic rather than UX-specific.

**Open question.** If Cluster B becomes a skill, does it cite Sweller directly or defer to `THEORETICAL-FOUNDATIONS.md` Section 6? The methodology requires claims to trace to sources; it does not say whether a skill may lean on the project's own grounding document rather than re-citing. Worth settling once, since it will recur.

---

## Consider — structure so far (through principle 15)

Recorded here because the build rule assembles candidates at section boundaries. Two clusters and three standalones have emerged. Updated as the section progresses.

**Cluster A — *UI is not downstream*** (principles 2, 3, and 7 in support)
The visual and interaction layer is where usability is decided, not decoration applied afterwards. Supported by principle 8, since the aesthetic-usability effect is further evidence that visual quality does real work.

**Cluster B — *Attention is finite; order and emphasis are how you spend it*** (principles 6, 9, 10, 11, 12)
Writing, rationed distinctiveness, sequence position, load management, and the minimalism debate are five faces of one constraint. The unifying line: **emphasis is a budget, and forgetting is how you fund it.** This cluster travels furthest beyond interfaces — it already describes log levels, alert discipline, commit subjects, design-doc introductions, and Output Protocol 10.7.

**Principle 11 supplies the theory.** Sweller's cognitive load theory names the constraint the other three apply, and this repository **already cites Sweller** in [`docs/THEORETICAL-FOUNDATIONS.md`](../../docs/THEORETICAL-FOUNDATIONS.md) Section 6 — for skill body structure and selective surfacing, in a domain with no interfaces in it. A theory that independently grounds both a UX cluster and the project's own pedagogy is strong evidence the cluster is not UX-specific.

**Standalone A — problem definition** (principles 1 and 4+9 combined)
Folds into [`technical-design-process`](../../plugins/swe-assistant/skills/technical-design-process/SKILL.md) Step 3, extended with *the best solution may not be the one anyone described*, bounded by MAYA.

**Standalone B — ethics** (principle 5)
The strongest independent skill candidate in the section, and arguably not UX at all. Does not need to wait for the section to finish.

**Standalone C — the measurement hazard** (principle 8)
Folds into `technical-design-process` Step 5 as a validity caution on prototype feedback. The most immediately actionable item so far.

**Note on Cluster B's reach.** It is the only cluster whose content is already load-bearing across the existing skill set without having been named, and now the only one with a theoretical anchor the project already holds. That makes it the most likely candidate to become something domain-agnostic that other skills reference, rather than a UX skill — echoing the open question first raised at principle 2, now with better evidence behind it.

**Cluster C — *Time is a design material*** (principles 13, 14, 15)

Three decisions about the user's time rather than their attention: **how fast you answer them** (13), **when you deliberately slow them down** (14), and **how long you have before they leave** (15). The cluster's spine is that all three are threshold effects — there is a value past which behaviour changes in kind, not in degree — and all three are consequently invisible to aggregate statistics. That last property is what makes the cluster transfer to engineering: it is the same lesson [`metrics`](../../plugins/swe-assistant/skills/metrics/SKILL.md) teaches about histograms and averages, arrived at from the human side.

Note that 13 and 14 are a thesis/antithesis pair (speed as the goal; friction as a deliberate purchase), which makes this the second cluster whose members argue with each other — see the standing design note below.

---

### 12. Less is a bore

**What it says.** Robert Venturi's riposte to Mies, coined roughly two decades after *less is more* (*Complexity and Contradiction in Architecture*, 1966), arguing for personality and maximalism. The principle warns against applying minimalism everywhere, which is part of why so many applications now look alike. That homogeneity is also an opportunity: in a market where everything resembles everything else, difference attracts attention. The author closes: **"If a design is difficult to use, it's neither maximalist nor minimalist — it's just bad."** Design still has to function.

**11 and 12 are a deliberate pair, and the closer is the load-bearing sentence.** Neither principle stands alone. Presented together they are thesis and antithesis, and the resolution is in the final line: **usability is the floor; the minimal/maximal choice happens above it.** Anything built from either principle should carry the pair, not one half.

**Three principles now constrain each other in a structure the book does not map.**

- **Principle 3 sets the floor** — usability decides whether the thing works at all.
- **Principle 9 sets the ceiling** — MAYA: differentiate up to the limit of acceptability, no further. Loewy bounds Venturi exactly as he bounded principle 4's argument for innovation.
- **Principles 11 and 12 argue over the space between.**

That structure is more useful than any of the four individually and is a candidate for how a derived skill would be organised.

**Terminological trap — flag this hard.** Venturi's title argues **for** complexity. That is not Ousterhout's complexity, which [`managing-complexity`](../../plugins/swe-assistant/skills/managing-complexity/SKILL.md) defines as *anything related to the structure of a system that makes it hard to understand and modify*. **Venturi means richness and ambiguity; Ousterhout means cost.** Same word, opposite valence, and both sources are now in play in this project. Any material drawing on both must keep them separate or it will produce incoherence.

**The transferable engineering content is innovation tokens.** [`choose-boring-technology`](../../plugins/swe-assistant/skills/choose-boring-technology/SKILL.md) holds that novelty draws on a limited budget: spend it where it earns something and use boring conventions elsewhere. **Visual differentiation is a token spend.** That reframes the principle usefully — being different is not free, it is a purchase, and the question is whether *this* difference is worth what it costs in unfamiliarity. Which returns once more to Cluster B: a budget for a scarce resource.

**Note on homogenisation.** The convergence the principle observes has a specific cause for engineers: component libraries and design systems mean inheriting somebody else's visual decisions wholesale. That is efficient and it is also the mechanism producing sameness. Worth stating plainly, because for an engineer the choice is rarely *minimal or maximal* in the abstract — it is *accept the library's defaults or deviate from them*, which is the same decision wearing work clothes.

For anyone extending an **existing** design system rather than starting fresh, the live tradeoff is not minimalism versus maximalism at all: it is **consistency with what exists versus differentiation from it**, with an existing codebase weighting one side.

**Verdict:** `cluster` into **Cluster B**, paired with principle 11. The pair contributes the floor-and-ceiling structure above, and the innovation-token reframing is the part that transfers cleanly to engineering work.

**Open question.** Does the differentiation argument survive outside consumer markets? It assumes attention is contested and that being noticed has value. For internal tools, operational software, and products people use because they must rather than because they chose to, standing out may carry cost with no corresponding benefit — see the transfer condition recorded at principle 7.

---

## Standing design note — hold the disagreement, don't resolve it

*Raised at principle 12; governs every skill derived from this file and now generalized into the methodology.*

Principles 11 and 12 are not merely two sides of a table. **They complement each other in a conversation.** The value is not in deciding which is correct — it is in being able to raise the other side's argument at the moment a decision is being taken: *given situation X, which direction, and why?*

**This generalizes past 11/12.** Research and practice are full of people who disagree for good reasons. The real world is a gray area, and taking one side and closing the question forfeits what the other side knows. Carrying the whole spectrum of the argument is what makes a position usable across varied situations rather than only the one it was written for.

**Consequences for this file.** Every genuine disagreement already logged here is material to preserve rather than a defect to resolve:

- **Principle 4 vs. YAGNI** — surpassing expectations against not building what isn't needed.
- **Principle 6** — emotional warmth against precision in interface language.
- **Principle 8 vs. principle 3** — the aesthetic-usability effect against usability as ground truth; principle 8 is itself the measurement hazard.
- **Principle 12 vs. Ousterhout** — complexity as richness against complexity as cost.

**Where it went.** Promoted to [`METHODOLOGY.md`](../../docs/METHODOLOGY.md) Design Principle 3.6, *Preserve productive disagreement*, grounded in Perry's scheme (1970) at [`THEORETICAL-FOUNDATIONS.md`](../../docs/THEORETICAL-FOUNDATIONS.md) Section 4.2. The bounding condition recorded there matters as much as the principle: it applies where the disagreement is **real**, not to questions that merely have two describable sides.

**The mechanism a derived skill uses.** State the positions, name what each buys and costs, then ask which situation the user is in. The skill supplies the argument; the user makes the call.

---

### 13 — Provide feedback quickly

**What it says.** Draws on Walter J. Doherty and Ahrvind J. Thadani, *The Economic Value of Rapid Response Time* (IBM Systems Journal, November 1982), which reset the expected response-time requirement from ~2 seconds to **400ms**. The finding was not that faster is nicer but that **productivity rises more than in direct proportion to the drop in response time** — superlinear, not linear. When machine and user interact at a pace where neither waits on the other, throughput rises, work quality improves, and satisfaction goes up.

Jakob Nielsen's three thresholds:

- **0.1s** — feels instantaneous.
- **1s** — the user notices the delay but their flow of thought survives.
- **10s** — the outer limit of held attention.

Speed is framed as the ultimate usability metric, and often the thing people remember most.

**The part worth stating that the principle doesn't.** Nielsen's thresholds are not his — he traces them to Robert B. Miller (1968) — and he notes they have not changed in the decades since, because **they are properties of human perception and cognition, not of technology.** That makes them one of the very few UX constants: hardware gets faster, the thresholds do not move. An engineering target derived from them does not go stale.

**Collides with.** [`metrics`](../../plugins/swe-assistant/skills/metrics/SKILL.md) most directly — it teaches histograms over averages and the SLO connection, but never says where target *values* should come from. Also [`on-call-shift`](../../plugins/swe-assistant/skills/on-call-shift/SKILL.md) (SLI/SLO/SLA), [`tracing`](../../plugins/swe-assistant/skills/tracing/SKILL.md), [`operator-playbook`](../../plugins/swe-assistant/skills/operator-playbook/SKILL.md).

**The sharpest engineering transfer — thresholds are perceptual, so they bind per interaction, not on the average.** This is the one to lead with. Latency targets are conventionally set by what's achievable or by percentile habit (*p99 under 500ms*). Nielsen gives a target grounded in human limits instead. But because the limit is perceptual, **every individual interaction either cleared it or didn't** — there is no such thing as an averagely-interrupted train of thought. A service at p50 80ms and p99 4s is not fast with a rough edge; it drops one interaction in a hundred past the flow-of-thought limit, and those are the ones users remember. `metrics` already says the average lies and the tail matters; this explains *why the tail is where the human sits*.

**Second transfer — the thresholds tell you which kind of problem you have.** This is a design-decision rule, not a performance target:

- **Under ~1s** — a performance problem. Optimise.
- **1–10s** — a performance problem you also owe feedback on: the system must visibly indicate it is working.
- **Over 10s** — no longer a performance problem. It is an **architecture problem**: background the work, allow the user to leave and return, report progress against a known total. Making a 30-second operation into a 20-second one does not fix it; removing the user's obligation to wait does.

Engineers routinely treat the third case as the first and optimise into a wall.

**Third — Doherty cuts against the "fast enough" instinct.** The common engineering position is that nobody consciously perceives 300ms versus 100ms, so the work isn't worth it. Doherty's result is that conscious perception is the wrong instrument: user *behaviour* changes below the threshold — think time drops, exploration rises, throughput goes superlinear — without anyone reporting that the system feels different. **Latency work driven by complaints therefore systematically under-invests**, which is the same failure `metrics` already names as *users stop telling you because they've left*.

**Fourth — a genuine disagreement, logged under [Design Principle 3.6](../../docs/METHODOLOGY.md).** Perceived latency can be bought without buying real latency: optimistic UI, skeleton screens, prefetching. **Both sides are real.** Optimistic UI legitimately satisfies the perceptual threshold and is the correct call for high-frequency, low-stakes, reliably-succeeding actions. It is also a claim about state that has not happened yet, and when the write fails the rollback lands *after* the user has moved on — worse than the wait would have been. *What decides it:* the failure rate of the underlying operation and the cost of reversing a wrong optimistic display. Cheap to reverse and rarely fails, show it optimistically; expensive to reverse or fails often, make them wait and say why. Fake progress bars sit on the far side of this and belong with principle 5 — that is deception, not perceived performance.

**Internal links.** Principle 9 (people remember the unusual) explains why slowness is disproportionately memorable — a stall is an anomaly and gets encoded as one. Principle 3 supplies the floor this sits on: speed cannot rescue a design that doesn't work. Principle 8 is the counterweight — an attractive slow product may be forgiven longer than it deserves, which is a measurement hazard, not a licence.

**Verdict:** `fold` into [`metrics`](../../plugins/swe-assistant/skills/metrics/SKILL.md) — the most directly actionable engineering content in the book so far, and it lands in an existing gap rather than needing a new skill. Folded on logging.

**Open question.** The 400ms figure came from 1982 terminal transactions. The three Nielsen thresholds are perceptual and should hold; Doherty's specific number is an empirical result from a particular workload and probably should not be quoted as a universal target. Worth keeping the thresholds and the superlinearity claim, and treating 400ms as historical context rather than a number to put in an SLO.

---

### 14 — Friction isn't always bad

**What it says.** Unwanted friction should go, but not every interaction should be frictionless. Where consequences are serious, users should be made to slow down and attend to what they are about to do. Cites Böhme and Köpsell (CHI 2010) on users clicking through agreements without reading them. Closes on the designer's obligation: since what we build has tangible effects on people's lives, we should not exploit inertia, and should hold the line on security and safety.

**The study says something sharper than "people don't read," and it changes the engineering advice.** Rainer Böhme and Stefan Köpsell, *Trained to Accept? A Field Experiment on Consent Dialogs* ([CHI 2010](https://dl.acm.org/doi/10.1145/1753326.1753689)) — one dialog in 2×2×3 variations across **80,000 users** of a live privacy tool. The headline finding is **habituation**: users **"blindly accept terms the more their presentation resembles a EULA."** The resemblance itself is the failure mechanism. Two further results:

- **Politeness backfired.** Polite phrasing and buttons signalling a voluntary choice *decreased* consent, against what social psychology predicts.
- **Heuristic processing dominated systematic processing** — measured via response latency and whether users consulted help. People were not deciding; they were pattern-matching and moving on.

**The consequence, which the principle doesn't draw: a confirmation dialog inherits the trained reflex from every dialog that came before it.** Familiarity is not neutral — it is the thing that drains the gate of meaning. So *"are you sure? [OK]"* is not weak friction, it is close to no friction, and no amount of making it scarier fixes it. What works is friction that **cannot be habituated because it demands task-specific input**: typing the resource name. You cannot muscle-memory your way through `prod-cluster-eu-west-1`. [`operational-tools`](../../plugins/swe-assistant/skills/operational-tools/SKILL.md) already recommends type-the-name; this supplies the mechanism, which is the difference between teaching it and cargo-culting it.

**And it applies to your own team, not just end users.** The `Are you sure? [y/N]` in a deploy script is trained away within a week; engineers add `--force` and alias past it. That is the same heuristic processing, in people who know exactly what the gate is for. `operational-tools` already warns that a bad tool is worse than none because it gives *the illusion of safety* — this is that failure with a named cause.

**Collides with.** [`operational-tools`](../../plugins/swe-assistant/skills/operational-tools/SKILL.md) (the auth/RBAC callout), [`change-discipline`](../../plugins/swe-assistant/skills/change-discipline/SKILL.md), [`progressive-rollout`](../../plugins/swe-assistant/skills/progressive-rollout/SKILL.md) (gates), [`idempotency`](../../plugins/swe-assistant/skills/idempotency/SKILL.md), and principle 5's ethics material.

**The rule the principle implies: friction should be proportional to irreversibility × blast radius, not to how dangerous the action feels.** Deleting one row of your own test data feels dangerous and isn't. Editing a config value feels routine and can be global.

**A genuine disagreement, logged under [Design Principle 3.6](../../docs/METHODOLOGY.md).** The dominant usability position (Nielsen, Tognazzini) is that **undo beats confirmation** — a confirmation taxes the 99% who meant it, and gets habituated anyway, while undo costs nothing until it's needed and actually works. Against that: undo is often not implementable, and offering it where it doesn't really exist is worse than a gate. *What decides it:* **whether the action is genuinely reversible.** And engineering has a third move the UX framing misses — **change the reversibility instead of gating the action.** Soft delete with a retention window, expand-and-contract migrations, delayed execution: these convert an irreversible action into a reversible one, which beats both confirming and undoing. [`evolvable-data`](../../plugins/swe-assistant/skills/evolvable-data/SKILL.md)'s expand-and-contract is exactly this — **friction as architecture**, imposed because the drop is irreversible, not because it feels risky.

**Pairs with 13 — the book's second explicit thesis/antithesis.** Principle 13 says speed is the ultimate usability metric; 14 says not always. The synthesis: **speed is the default, and friction is a deliberate purchase made where consequences are irreversible.** That two such pairs now exist is further support for Design Principle 3.6 being the right shape for derived skills — the book keeps arguing with itself on purpose.

**The ethics half, and a clean test for it.** *"Don't exploit inertia"* has a sharp operational form: **is the friction placed where the consequence is, or where the revenue is?** One-click to subscribe and seven screens to cancel is the same mechanism as a safety gate, aimed the other way. Böhme and Köpsell supply the mechanism principle 5 only asserts — this is *why* deceptive design works, and the absence of friction where consequence is high is as much a choice as its presence where consequence is low. This materially strengthens the ethics skill candidate (Standalone B).

**Verdict:** split, honestly. `fold` the engineering half into [`operational-tools`](../../plugins/swe-assistant/skills/operational-tools/SKILL.md) — done on logging. `cluster` the ethics half with principle 5. Separately, 13+14 form **Cluster C — the pace of interaction is a design decision**, alongside Clusters A and B.

**Open question.** If habituation defeats any friction pattern once it becomes standard, then type-the-name is on a clock too — it is already common enough at GitHub, AWS, and Stripe that the reflex may be forming. Does that imply safety gates need periodic redesign, or is task-specific input structurally immune because the input can't be memorised? I suspect the latter, but the study's mechanism doesn't obviously guarantee it.

---

### 15 — First impressions matter

**What it says.** Drawing on Microsoft Research work by Chao Liu, Ryen W. White, and Susan Dumais: users who don't see or grasp a page's value within about ten seconds leave. The author's claim is that the impression is carried by **design rather than content**.

**The paper's mechanism is far more useful than the ten-second number.** *Understanding Web Browsing Behaviors through Weibull Analysis of Dwell Time* ([SIGIR 2010, pp. 379–386](https://dl.acm.org/doi/10.1145/1835449.1835513)). The move is to treat page abandonment as **system failure in reliability analysis** and fit dwell time with a Weibull distribution. What that reveals is significant **negative aging**: the hazard rate *falls* as time on page rises. A page is the opposite of a wearing machine part — the longer someone stays, the less likely they are to leave. The authors name the resulting behaviour **"screen-and-glean."**

So there are **two regimes, not a countdown**: a brief high-hazard *screening* phase, and — if it is survived — a low-hazard *gleaning* phase measured in minutes. The practical consequence is not "you have ten seconds" but **effort spent inside the screening phase has a structurally different return than effort spent anywhere else in the experience.**

**Citation hygiene — the study doesn't support the claim the principle attaches to it.** Liu, White, and Dumais establish the *shape* of abandonment, not its *cause*; nothing in a dwell-time distribution says whether people leave because of design or content. The claim that first impressions are visual is properly licensed by **Lindgaard, Fernandes, Dudek, and Brown (2006)**, *Attention web designers: You have 50 milliseconds to make a good first impression!* (*Behaviour & Information Technology*) — 50ms being far too short to read anything, which is exactly why it isolates the visual channel. **Right claim, wrong paper.** Anything derived from this principle should cite both and say which does which. Worth noting as the second citation-precision issue in the book, after principle 13's 400ms.

**The pattern worth naming — the book has now made the same statistical point twice.** Principle 13: latency thresholds are perceptual, so they bind per interaction and the average lies. Principle 15: abandonment hazard is front-loaded, so the average dwell time lies. **Both are threshold effects concealed by aggregate statistics**, and both are the lesson [`metrics`](../../plugins/swe-assistant/skills/metrics/SKILL.md) already teaches — histograms over averages, the tail is where the human is. The reading keeps re-deriving the repository's own metrics discipline from the human side, which is good evidence the discipline is right rather than merely conventional.

**Collides with.** No skill cleanly, which is the finding — see the gap below. Adjacent: [`metrics`](../../plugins/swe-assistant/skills/metrics/SKILL.md), [`operational-tools`](../../plugins/swe-assistant/skills/operational-tools/SKILL.md), [`new-team-onboarding`](../../plugins/swe-assistant/skills/new-team-onboarding/SKILL.md).

**Engineering transfer — time-to-first-success is the hazard metric.** Everything shipped to other engineers has a screening phase: a library, an internal service, a CLI, a README, a first week on a team. The window is longer than ten seconds — perhaps ten minutes for a library — but the structure is identical: high early abandonment, then commitment. Concretely measurable and almost never measured: time from install to first successful call; whether the quickstart survives copy-paste; whether the first error message on misconfiguration is legible. Teams instrument the steady state and leave the screening phase dark, which is exactly backwards given where the hazard is.

**Why the screening phase is systematically under-served: curse of knowledge.** READMEs, quickstarts, and onboarding docs are written by the person with the most context — structurally the worst author for a screening-phase artifact, because they can no longer perceive the screen they are being asked to design. This is the same failure [`operational-tools`](../../plugins/swe-assistant/skills/operational-tools/SKILL.md) already names as *the operator at 2am does not have the mental model*, and it argues for the same fix: have someone without the context walk it.

**The gap this exposes — and it is a real one.** Nothing in the repository owns **designing the first encounter with a thing you ship.** `new-team-onboarding` is deliberately the newcomer's own playbook and says so explicitly under *When NOT to use*: *"the user is asking about onboarding others… the content is reusable but the framing is different."* The repository has the receiving side and not the designing side. Skill candidate: **first-run experience** — READMEs, quickstarts, developer onboarding, first-error legibility, time-to-first-success as an instrumented metric. Holding to the build rule: recorded as a candidate, assembled at the section boundary, not built from one principle.

**Verdict:** `cluster` into **Cluster C**, and log the skill candidate above.

**Third contradiction — checked, and it holds with one correction.** *(Verified after the section closed; was logged here as unverified.)*

**Tuch, Presslaber, Stöcklin, Opwis & Bargas-Avila**, *The role of visual complexity and prototypicality regarding first impression of websites* (*International Journal of Human-Computer Studies* 70(11), 2012). 119 real website screenshots, visual complexity crossed with prototypicality, shown at 50/500/1000ms in study 1 and at **17/33/50ms** in study 2. Both factors move aesthetic judgment **within 17 milliseconds**.

The mechanism is **processing fluency** — **Reber, Schwarz & Winkielman**, *Processing Fluency and Aesthetic Pleasure* (*Personality and Social Psychology Review* 8(4), 2004). Ease of processing is itself experienced as pleasure, and prototypicality is one of the properties they trace to it, alongside symmetry, figural goodness, and repetition.

**So the contradiction is real: typicality is liked, distinctiveness is remembered**, and it collides with principle 9 and principle 12 exactly as suspected. MAYA is the practitioner's compromise between the two findings, which is a point in Loewy's favour.

**The correction, and it is not the obvious guess.** At the shortest exposures **visual complexity dominates, not prototypicality** — PT's effect is measurably weaker than VC's at 17–50ms, and *"with increasing presentation time the effect of PT becomes as influential as the VC effect."* My hypothesis had typicality winning the screening phase outright. It doesn't: **simplicity wins the first blink; typicality catches up over slightly longer encounters.** Folded that ordering into [`interface-tradeoffs`](../../plugins/swe-assistant/skills/interface-tradeoffs/SKILL.md) rather than the version originally guessed.

**A connection worth recording separately.** Processing fluency puts principle 8 (the aesthetic-usability effect) adjacent to Cluster B's cognitive-load spine rather than in its own aesthetic category: **easy to process → feels pleasant → gets misread as usable.** Same constraint, different observable. Added to [`interface-decisions`](../../plugins/swe-assistant/skills/interface-decisions/SKILL.md)'s aesthetic-usability callout. Whether Sweller's load and Reber's fluency are the *same* construct is beyond what these sources establish — stated as adjacency, not identity.

---

### 16 — UX design isn't timeless

**What it says.** Presents Dieter Rams' ten principles of good design (Braun, 1970s–80s) — innovative, useful, aesthetic, understandable, unobtrusive, honest, long-lasting, thorough to the last detail, environmentally friendly, and as little design as possible. The author then rejects **principle 7** for UX specifically: the field and its practices endure, but no interface is timeless. How we interact with computers depends on the hardware and software available at that moment, so an interface is always a product of its time.

**The claim is true of some layers and false of others — and this book has already contradicted itself on it.** At principle 13 the note records that Miller's response-time thresholds *"have not changed in fifty years because they are properties of human perception and cognition, not of technology,"* and that a target derived from them does not go stale. Principle 16 says nothing in UX lasts. Both are right about different strata:

| Layer | Example | Half-life |
|---|---|---|
| **Human** | perceptual thresholds (13), serial position (10), cognitive load (11) | effectively fixed |
| **Concept** | undo, copy/paste, hyperlink, search, direct manipulation | decades |
| **Convention** | hamburger menu, pull-to-refresh, floating action button | ~a decade, platform-bound |
| **Expression** | skeuomorphism, flat, neumorphism, glassmorphism | a few years, fashion-driven |

The author's claim holds cleanly for **convention** and **expression** and fails for **human** and **concept** — copy-and-paste has survived every substrate change since the 1970s. This stratification is more useful than the principle as stated, because it says **where to invest**: effort in the top two layers compounds, effort in the bottom two is consumable by design.

**Rams isn't wrong; he was working a different layer.** A Braun radio's affordances are bounded by human hands, which do not change. Interfaces sit on a substrate that does. Logged as a [3.6](../../docs/METHODOLOGY.md) disagreement whose **deciding condition is the layer** — Rams' longevity claim is sound for anything constrained by the body, and unsound for anything constrained by the platform.

**Collides with.** [`software-entropy`](../../plugins/swe-assistant/skills/software-entropy/SKILL.md) directly — see the fold. Also [`choose-boring-technology`](../../plugins/swe-assistant/skills/choose-boring-technology/SKILL.md), [`technical-debt`](../../plugins/swe-assistant/skills/technical-debt/SKILL.md), [`evolvable-apis`](../../plugins/swe-assistant/skills/evolvable-apis/SKILL.md).

**The fold — a fourth driver of entropy that the skill is missing.** `software-entropy` names three causes of mess, and **all three require somebody to change something**: developers differ in style, stacks and requirements evolve, fixes accrete complexity. Principle 16 describes the opposite mechanism — **the artifact is untouched and the world moves under it.** Dependencies deprecate, platform conventions shift, browser defaults change, accessibility expectations rise, user expectations reset against whatever they used yesterday. **You can rot by standing still.** The mitigations differ too: linters, code review, and continuous refactoring all act on code being written, and none of them detects context drift.

**The design response is shearing layers.** Stewart Brand, *How Buildings Learn* (1994), extending Frank Duffy: a building is site, structure, skin, services, space plan, and stuff, each changing at a different rate, and an adaptive building **lets the differently-paced layers slip past one another rather than coupling them rigidly**. Brand later generalised this as *pace layering*. This is exactly the answer to principle 16: if the surface has a short half-life, the architecture's job is to make it **cheap to replace without disturbing what is slow.** That is [`evolvable-apis`](../../plugins/swe-assistant/skills/evolvable-apis/SKILL.md) and [`managing-complexity`](../../plugins/swe-assistant/skills/managing-complexity/SKILL.md)'s encapsulation arriving from architecture rather than from computer science — and it makes the UI's short lifespan an argument *for* clean boundaries rather than a reason to care less about it.

**Reframes an organisational argument worth having.** Teams treat a redesign as evidence the original design was wrong. Under this principle, redesign of the convention and expression layers is **scheduled maintenance**, budgeted like dependency upgrades. What *would* be a failure is a redesign that has to reach through into the concept or data layers because they were never separated.

**The trap.** *"Interfaces are products of their time"* is also the standard justification for chasing fashion. The condition that separates the two: does the change serve a **substrate shift** — touch arrived, screens shrank, a new accessibility requirement landed — or a **fashion cycle**? Substrate shifts justify rework. Fashion cycles spend the user's relearning budget, which principle 9 bounds with MAYA and principle 12 prices as innovation tokens.

**Resolves an apparent conflict with `choose-boring-technology`.** Boring technology says prefer long track records; principle 16 says interfaces are of their moment. These only conflict if the system is one layer. Once stratified the rule is clean: **boring substrate, disposable surface.**

**Verdict:** `fold` into [`software-entropy`](../../plugins/swe-assistant/skills/software-entropy/SKILL.md) — done on logging. Not a Cluster C member: C concerns the *user's* time inside an interaction, this concerns the *artifact's* lifespan. Standing alone for now as the durability thread; likely to attract company later in the book.

**Open question — checked, and the answer is no, it is not my construction.** *(Verified after the section closed. Two prior claims exist; both would have gone uncited.)*

**1. Foley & van Dam's four-level model (1982)** — conceptual / semantic / syntactic / lexical, borrowed explicitly from programming-language design: the user's mental model, the meanings conveyed by input and output, how units assemble, and the precise mechanisms that specify them. Adjacent to the table above and **stratified on a different axis**: theirs is *level of abstraction*, mine is *rate of change*. The layers do correlate — deeper is generally more durable — but they are not the same claim, and theirs has no equivalent of the *human* layer, because perceptual thresholds and memory limits are not part of the interface language at all. Cite it as prior art on the shape, not as the same taxonomy.

**2. Pace layering applied to interfaces — already done, repeatedly, and not by me.** Mark Boulton connected Brand's pace layers to design work in **2018**; Ben Callahan wrote *Design System Shearing Layers*; Jim Nielsen wrote *UI Pace Layers* in 2025. The move recorded at principle 16 — take Brand's differently-paced layers and apply them to interface durability — is an established practitioner framing with years of writing behind it. **What I logged as an original construction is a known one.**

**What survives as an actual contribution is narrow:** the **human layer** underneath the others. Neither Foley & van Dam nor the pace-layering writers include a stratum of things that do not change at all — Miller's thresholds, serial position, working-memory limits. That layer is the one that resolves the principle 13 / principle 16 contradiction, so it earns its place, but the other three are borrowed and must be attributed.

**And Brand supplies something the table was missing.** It was static — four half-lives, sitting there. Brand's actual claim is dynamic: **"fast learns, slow remembers"**, and *"the fast parts gradually suggest things to the building which get integrated into the slow parts."* Applied here, that is how the hamburger menu happened: an expression-layer experiment that worked got promoted into convention. **The layers are not just different speeds; the fast ones propose and the slow ones adopt.** Folded that into [`software-entropy`](../../plugins/swe-assistant/skills/software-entropy/SKILL.md), which already carries the shearing-layers material.

**Not shipping the four-layer table itself into a skill.** Now that it is known to be derivative, its remaining job — reconciling two of this book's principles — is a reading-notes insight rather than a runtime one. Recorded here; not worth a skill's context budget.

*(One caveat on the practitioner sources: the frequently-quoted figure that ~75% of teams report their design system moving slower than their products comes from an industry survey, not peer-reviewed work. Usable as illustration, not as evidence.)*

---

### 17 — Nothing lasts forever

**What it says.** A digital design's longevity is guarded by whoever commissioned it. When the people on the client side turn over, the odds of the design surviving intact go to roughly nothing. The author's own read is that this is something to accept rather than fight.

**Maintainer's read, and I agree: this is a personal reflection rather than a working principle.** Logged for completeness. What follows is the small amount that does transfer, and an explicit note that it required no change to the skill set.

**The one transferable claim — and the repository already holds it.** If design survival is an organisational property rather than a quality property, then the thing that outlives turnover is **the written rationale, not the artifact**. [`design-doc`](../../plugins/swe-assistant/skills/design-doc/SKILL.md) already says this twice and better: the document *"becomes valuable later, asymmetrically — decisive six months later when someone asks why the system works this way, or when a new engineer needs the context,"* and, on losing edit history, *"that history is often the most valuable part — it's what stops the team relitigating a settled decision next year."* Checked before writing; no addition warranted.

**The distinction worth keeping — 16 and 17 decay for different reasons and take different countermeasures.** Both say the work won't last, which makes them easy to collapse into one idea. They shouldn't be:

| | Cause | Countermeasure |
|---|---|---|
| **16** | context drift — the artifact is untouched, the world moves | shearing layers; make fast layers cheap to replace |
| **17** | ownership turnover — the artifact is fine, the guardian left | written rationale that survives the person |

Neither countermeasure helps against the other's cause. Clean boundaries do nothing when a new stakeholder wants a fresh look; a decision record does nothing about a deprecated dependency. **The pairing is the contribution here**, not principle 17 alone.

**A link back to existing skills.** [`software-entropy`](../../plugins/swe-assistant/skills/software-entropy/SKILL.md) and [`changing-legacy-code`](../../plugins/swe-assistant/skills/changing-legacy-code/SKILL.md) both instruct the reader to find out *why* strange code exists before changing it. Principle 17 explains why that information is usually unavailable: **the person who held the reasoning moved on and it was never written down.** 17 is the supply side of the problem those two skills handle on the demand side. Worth knowing; not worth a skill edit.

**Verdict:** `context`. **The first principle in this reading to produce no change to the skill set** — recorded deliberately, since a reading practice that always finds something to add is not reading, it is confirmation bias with a commit history.

**Separate observation, not derived from this principle.** Grepping for it while checking the above: **Conway's Law appears nowhere in the repository** — not in any skill, not in the docs. Principle 17's mechanism is roughly its dynamic form (the system tracks the org, so when the org changes the system comes under pressure to change with it, independent of technical merit). That absence is a real gap and probably a significant one, but it is far too large to hang off a personal reflection at the end of a UX chapter. Logged here so it isn't lost.

---

---

## Consider — what the section produced

*Written at the section boundary, per the build rule. The Consider section ran principles 1–17.*

**Five new skills**, taking the repository from 44 to 49:

| Skill | Built from | Fires when |
|---|---|---|
| `interface-decisions` | Cluster A (2, 3, 7, 8) | building or changing a user-facing surface |
| `rationing-attention` | Cluster B (6, 9, 10, 11, 12) | deciding what to emphasize, in any medium |
| `interface-tradeoffs` | 11/12 pair, generalised via Design Principle 3.6 | a contested design call |
| `interface-copy` | Standalone from 6 | writing labels, errors, empty states |
| `design-ethics` | Standalone B (5, mechanism from 14) | a design that may work against its user |

**Folds completed at the boundary** (held per the build rule):

- `technical-design-process` **Step 3** — stakeholders are not users; establish context of use; the best solution may not be the one anyone described, bounded above by MAYA. *(principles 1, 4, 9)*
- `technical-design-process` **prototype callout** — the aesthetic-usability effect as a validity caution on prototype feedback. *(principle 8)*
- `design-doc` — the *UI/UX Changes* template section given its weight. *(principle 3)*

**Folds completed during the reading:** `metrics` (13), `operational-tools` (14), `software-entropy` (16).

**Two judgments worth recording.**

`rationing-attention` was deliberately built **domain-agnostic** rather than as a UX skill, following the note at principle 11: the constraint is cognitive, so it holds for logs, alerts, dashboards, and documents as much as for screens — and this repository was already applying it in four places without naming it. Interfaces are its primary worked domain, not its scope.

`interface-tradeoffs` is the only skill in the repository whose *shape* came from the maintainer rather than a source. It is Design Principle 3.6 given a situation to fire in.

**Built after the section closed:** [`first-run-experience`](../../plugins/swe-assistant/skills/first-run-experience/SKILL.md) (from principle 15) — READMEs, quickstarts, first-error legibility, time-to-first-success as an instrumented metric. The gap was real and the repository had stated it itself: `new-team-onboarding` explicitly declined the designing side under *When NOT to use*, and that bullet now routes here. Two supporting finds at build time — `configuration` already argued that a config with no required values is the friendliest possible first run, the discipline operating unnamed; and Newton's 1990 tapping study (tappers predicted 50% recognition, listeners managed 3 of 120) turned out to be the cleanest available statement of why an author cannot review their own README.

**Outstanding: none from this section.** *(Conway's Law is folded — see [`notes/conways-law.md`](./conways-law.md). The prototypicality question at principle 15 and the durability stratification at principle 16 are both resolved above.)*

---

## Empathize

*Section two. Per [`READING-LIST.md`](../READING-LIST.md) line 34 this is one of the two sections to read properly rather than skim.*

**The section epigraph is worth logging on its own.** *"We can design meaningful experiences that help people, or we can choose to deliberately mislead and coerce for personal gain."* Notable structurally: the book puts the manipulate-or-help choice at the **head of the section about understanding users**, not in a chapter of its own. That is the third time this thread has surfaced — principle 5, principle 14, and now as a section opener — which retroactively supports [`design-ethics`](../../plugins/swe-assistant/skills/design-ethics/SKILL.md) being a standalone skill rather than a callout inside something else.

### 18 — Accessibility first

**What it says.** Accessibility is essential for some and useful for everyone. The more it is designed for, the better the result for all users.

**Maintainer's read: thin. Agreed.** The claim is true, standard, and stated without argument. Logged mostly for the one place it is weaker than it sounds.

**The "helps everyone" claim does not hold uniformly, and relying on it is a tactical mistake.** Some accessibility work genuinely spills over — captions, contrast, plain language, keyboard navigation, clear focus states all serve people who were never the target. Some does not: correct screen-reader semantics help screen-reader users and automated tooling, and essentially nobody else. **If the case for accessibility is built on universal benefit and someone checks a case where the benefit isn't universal, the whole argument goes with it.** That is a real risk when the argument is being made to a sceptical stakeholder.

**The stronger form of the same idea is the persona spectrum** — Microsoft's inclusive design framing: **permanent, temporary, situational.** For touch: one arm; a broken arm; a new parent holding a baby. Their figure is the useful part — roughly **26,000 people a year in the US lose upper extremities, but counting temporary and situational impairment the population is over 20 million.** That converts a vague *"it helps everyone"* into an addressable-population argument, which survives scrutiny in a way the vague version does not.

**And for the work that genuinely doesn't spill over, the honest argument is the plain one:** these are users and they cannot use the thing. Not every case needs a business case, and reaching for one where it doesn't exist is what makes the whole position look like advocacy rather than engineering.

**Collides with — and the boundary holds.** [`READING-LIST.md`](../READING-LIST.md) line 37 records a deliberate decision: *"Accessibility references (WCAG 2.2, WCAG2Mobile, W3C COGA, platform guidance) are deliberately not on this list — they live with the project they serve, not here."* Principle 18 supplies no reason to move that line.

**But it does describe a pattern this repository already follows without having named it.** Accessibility content is present in exactly one substantive place — [`interface-copy`](../../plugins/swe-assistant/skills/interface-copy/SKILL.md)'s *plain language does double duty* callout, which takes W3C COGA because it converges with a practice the skill was already teaching. **That is principle 18 in operation:** accessibility enters this skill set where it is load-bearing for something else, and stays out where it would be a standalone concern belonging to the product. Worth stating explicitly so the pattern is deliberate rather than accidental.

**Verdict:** `context`. No skill change. The sharpened argument above is for the maintainer's Whimble work, where the case actually has to be made, rather than for this repository.

**Open question.** None. This one is what it appears to be.

---

### 19 — Allow for differences in digital literacy

**What it says.** Digital literacy is the skill and knowledge needed to evaluate, use, and create digital information, content, and tools. Where users vary in it, the interface has to work regardless — **design for the lowest digital literacy first** — and minimise fear and confusion. Three moves: language and interactions that are understood and context-appropriate; letting people go at their own pace; deliberate effort on help and instruction throughout. Then two more: **memory aids showing relationships between categories** (colour-coding), and **flexible learning pathways** that offer an entry level and ambiently educate users toward the more complex parts **in a scaffolded way**. And if the people entering data have lower digital literacy, the system itself should be designed for quality control.

**The word *scaffolded* is not a coincidence, and this is the entry's main finding.** [`THEORETICAL-FOUNDATIONS.md`](../../docs/THEORETICAL-FOUNDATIONS.md) Section 4 is built on Wood, Bruner and Ross (1976) and Vygotsky's ZPD — it is the mechanism this entire project's *method* rests on. Pereyra reaches the same theory from interface design, independently.

**This is the second such convergence.** At principle 11 the notes recorded that Sweller's cognitive load theory grounds both Cluster B and this repository's own pedagogy, in a domain with no interfaces in it. Now scaffolding does the same. **Two independent convergences on the same educational-theory base is materially better evidence that the methodology generalises than any argument for it would be** — recorded in `THEORETICAL-FOUNDATIONS.md` Section 4 accordingly.

**And it yields something the source doesn't say. Fading is constitutive of scaffolding.** The foundations document already states it: *"support that is gradually withdrawn as the learner internalises the task"*, and *"a skill the learner remains permanently dependent on is, in scaffolding terms, a failed scaffold."* Applied to interfaces: **an onboarding tour that cannot be dismissed, a wizard with no expert path, help text that never goes away — these are failed scaffolds.** Pereyra says *scaffolded* and stops; the fading half is where the actionable content is.

**Which exposes the tension the principle doesn't address.** *"Design for the lowest digital literacy first"* reads as costless. It isn't — **Kalyuga's expertise-reversal effect** (already cited in `METHODOLOGY.md`, `THEORETICAL-FOUNDATIONS.md`, and `LIMITATIONS.md`) holds that guidance which helps novices actively *degrades* expert performance, because redundant support is extraneous load for someone who already has the schema. So designing uniformly for the least confident user taxes everyone else, measurably.

**The resolution is not lowest-common-denominator design; it is dismissible scaffolding.** Set the floor for the least confident user, and make the support sheddable. That is the same resolution the repository already ships in [`design-doc`](../../plugins/swe-assistant/skills/design-doc/SKILL.md), whose Mode A / Mode B split exists for exactly this reason and cites Kalyuga for it. **A skill already solves this problem; no interface guidance in the repository does.**

**Collides with — and this is the clean fold.** [`input-validation`](../../plugins/swe-assistant/skills/input-validation/SKILL.md) is **entirely adversarial**: never trust input, the trust boundary, OWASP, injection, and every pitfall in its table is a security failure. It has no model of a user who is *trying to get it right and failing*. Principle 19's data-quality point supplies exactly that: same checks, opposite response — reject-and-reveal-nothing versus explain-and-preserve — and the strongest move is one layer up, making the invalid state **unenterable** rather than validating after the fact. Folded on logging.

**One more link worth keeping: fear is a deterrent, not just a risk.** For a user who is not confident with software, an action that might be irreversible does not merely carry risk — it stops them acting at all. That reframes the reversibility material in [`operational-tools`](../../plugins/swe-assistant/skills/operational-tools/SKILL.md) and [`interface-tradeoffs`](../../plugins/swe-assistant/skills/interface-tradeoffs/SKILL.md): **undo is not only safety, it is permission to explore**, and for this population it is what makes the product learnable at all.

**A correction to the principle's own advice.** It recommends colour-coding as a memory aid for category relationships without qualification. Colour as the *sole* carrier of a relationship fails WCAG 1.4.1 (*Use of Color*) and is invisible to a meaningful share of users. Colour plus a second channel — shape, label, position, icon — is the correct form. Noting it because the principle is in the *Empathize* section, which makes the omission slightly ironic.

**Verdict:** `fold`, done on logging — [`input-validation`](../../plugins/swe-assistant/skills/input-validation/SKILL.md) gains the supportive-validation callout, and `THEORETICAL-FOUNDATIONS.md` Section 4 records the convergence and the fading consequence. **Held for the section boundary:** the mixed-expertise interface material (design for the floor, make the scaffolding sheddable) is a strong cluster candidate and likely to attract company from later *Empathize* principles about user variation.

**Open question.** Is *digital literacy* the right axis, or a proxy for several — familiarity with this product, familiarity with software generally, reading level, confidence, and whether the person chose to use the tool or was assigned it? They pull apart: a confident user of other software meeting an unfamiliar domain looks like low digital literacy and is not. Worth resolving before anything is built on the term, because the design responses differ.

---

### 20 — Take extra care of seniors

**What it says.** Beyond removing unnecessary elements and making things bigger: minimise the number of icons across the interface, label things clearly, and remove the friction of account management — passwords especially. Framed as including the older population in the digital movement.

**The icon point is already covered, and it is the better half of the principle.** [`interface-decisions`](../../plugins/swe-assistant/skills/interface-decisions/SKILL.md) already carries the constraint from principle 7: *"a metaphor drawn from your own domain knowledge, **your own generation**, or your own culture may communicate nothing to the person using it,"* with the tooltip test attached. Principle 20 is that constraint instantiated for one population rather than a new claim. **No fold needed** — recording the coverage so it is not re-derived later.

**"Make everything bigger" is the weakest advice here and the most repeated in the wild.** It conflates three separate mechanisms that have different fixes:

- **Contrast sensitivity** declines with age — so larger text at low contrast helps nobody, and this is the failure that actually ships.
- **Presbyopia** is a near-focus problem — affected by type size, but also by viewing distance and line length.
- **Motor precision** — governed by target size *and* spacing. Bigger buttons that remain adjacent do little for mis-taps; separation does more.

*Bigger* is a proxy for all three and a poor one. Worth naming because the proxy is what gets implemented.

**The account-management point is the substantive one, and the principle gets its shape wrong.** *"Remove the friction"* is the wrong instruction: weaker password rules, longer sessions, and easier recovery are all attack surface, and this population is specifically targeted — elder financial abuse and family-member account takeover are documented patterns, not hypotheticals. So *make recovery easy* cuts badly in a predictable direction.

**The engineering answer is to change the mechanism, not weaken it.** Passkeys and WebAuthn remove the memorised secret entirely while being phishing-resistant, which is strictly better than relaxing password rules. Device trust and trusted-contact recovery move the friction **from the user's memory to the system**, which is the move the principle is reaching for and does not name. Logged as a [3.6](../../docs/METHODOLOGY.md) tension with a real resolution: accessible recovery and resistance to takeover are genuinely opposed *only* while the secret lives in the user's head.

**And it exposes a gap: this repository has no authentication skill.** Grepped — `password` appears in [`logging`](../../plugins/swe-assistant/skills/logging/SKILL.md) (do not log them) and in [`input-validation`](../../plugins/swe-assistant/skills/input-validation/SKILL.md) only as an OWASP category name. **Nothing owns password policy, session lifetime, account recovery, MFA choice, or passkey adoption** — all decisions engineers make routinely and get wrong in both directions. Skill candidate recorded; not built mid-section per the build rule, and it needs its own research pass rather than one principle's worth of material.

**The pattern across 18, 19 and 20 — this is the *Empathize* spine forming.** All three name a **population** and say *be careful with them*: disabled users, low-digital-literacy users, seniors. The transferable version is not a list of populations but a set of **capability axes** — vision, motor precision, memory load, domain familiarity, confidence, and whether the person chose the tool or was assigned it. Axes are designable against; demographics produce stereotypes and miss people who do not fit them. A 70-year-old retired engineer and a 70-year-old first-time user share an age and nothing relevant. This was logged at principle 19 as an open question about *digital literacy*; three principles in, it is a pattern and probably the cluster.

**Verdict:** `context`, plus a recorded skill candidate (**authentication and account lifecycle**). The icon material is already shipped; the size material is a correction rather than an addition; the account material is real but belongs in a skill that does not exist yet.

**Open question.** Does the book eventually reason in capability axes, or does *Empathize* stay population-shaped for all its principles? If the latter, the cluster's contribution is precisely the translation — and that would be a genuine addition rather than a restatement.

---

### 21 — Children are not small adults

**What it says.** Where adults tend to stick to the main path when looking for information, children try many different options — the author's own observation from her practice rather than a cited study, and worth marking as that source class. Defining the right age group matters much more than with adults, because developmental stages differ sharply. And you can make an app *slightly harder* to navigate in order to work with children's curiosity.

**The last clause is the interesting one, because it contradicts most of what came before it.** Principle 3 makes usability the floor, 13 makes speed the goal, 19 says minimise fear and confusion, 20 says remove friction. Principle 21 says add some, deliberately, for a population the book has otherwise been arguing to protect.

**It is not a contradiction once you separate the reasons for friction, and there turn out to be three:**

| Reason | Example | The test |
|---|---|---|
| **Consequence** (principle 14) | Type the cluster name to confirm | Is the action reversible? |
| **Engagement** (principle 21) | Exploration that rewards poking around | **Who benefits?** |
| **Accumulation** | Nobody decided; it is just there | Why is this here at all? |

[`interface-tradeoffs`](../../plugins/swe-assistant/skills/interface-tradeoffs/SKILL.md) covered only the first — its deciding condition was *reversibility and blast radius*, full stop. **That was a gap in something written three days ago**, and this principle found it. Folded on logging.

**The engagement case needs its own test because it is shaped exactly like a dark pattern.** Friction that makes the *user's* experience richer — discovery, mastery, a puzzle worth solving — is design. Identical friction that makes the *product's* numbers better is [`design-ethics`](../../plugins/swe-assistant/skills/design-ethics/SKILL.md)'s asymmetry test failing. From outside the mechanism is the same; only the beneficiary differs. **And children are the population where "engagement" is least defensible as a justification**, which makes it slightly uncomfortable that this is where the book raises it. To be fair to the author, exploration-for-learning is clearly what she means — but the sentence as written does not carry that limit, and anything derived from it must.

**Age is a worse proxy here than in principle 20, not a better one.** The principle says defining the right age group is *more* critical, which is still demographic reasoning. A six-year-old and a nine-year-old differ more than a forty- and a fifty-year-old, and unevenly — reading ability, motor precision, abstraction, and impulse control do not advance in step. So this strengthens rather than complicates the **capability-axes** reading forming across 18–20: the actionable question is *can they read, can they hit a 44px target, can they hold a two-step instruction*, not *how old are they*. (A reader will reach for Piaget's developmental stages here; worth knowing that the stage model has been substantially revised — children show several competencies earlier and less discretely than it claimed — so it should not be cited as settled.)

**The engineering-relevant part the principle omits entirely: products touching minors carry a regulatory layer.** COPPA in the US and the UK's Age Appropriate Design Code impose hard obligations that engineers implement — consent mechanics, data-collection limits, high-privacy defaults. **Canada has no children-specific equivalent**; PIPEDA applies generally and the OPC has issued guidance. Flagged rather than asserted, per the correction at principle 5: check what actually binds the product before citing anything. Relevant to the maintainer's own work only if the care marketplace ever serves families directly.

**Verdict:** `fold` — the friction-taxonomy gap in `interface-tradeoffs`, done on logging. Otherwise `context`: this repository's audience is mostly not building children's products, and the age-group material is domain-specific rather than transferable.

**Open question.** Does the exploration finding generalise beyond children — is *"tries many options"* versus *"sticks to the main path"* actually a developmental difference, or a **confidence and stakes** difference that happens to correlate with age? Adults explore freely in low-stakes software they did not pay for. If it is stakes rather than age, that is a considerably more useful finding and it belongs on the axes list.

---

### 22 — Design for learnability

**What it says.** Learnability is how easily someone can interact with a new product and how much effort it takes to learn new tasks in it. It is a form of usability, distinguished by the fact that users learn the interface *while* using it. The author looks to computer games for models. Three things to measure: how quickly people figure it out the first time, how quickly they improve on each repeat visit, and how easy it is once fully learned. For complex or novel products the goal is minimising the effort to become an **experienced** user — so if the interaction is genuinely new, low initial usability is not the alarm; failing to let people **ambiently learn while interacting** is.

**The three measurements are a curve, and that is the whole finding.** First-time success is the **intercept**, improvement per visit is the **slope**, ease once mastered is the **ceiling**. Nearly all usability measurement takes the intercept and calls it usability.

**Which means this principle argues directly against a skill built two days ago.** [`first-run-experience`](../../plugins/swe-assistant/skills/first-run-experience/SKILL.md) opened with *"time-to-first-success — the one metric worth having."* It optimises the intercept, and **the intercept can be raised at the ceiling's expense**: wizards, forced linear flows, unskippable hand-holding, and one-obvious-path interfaces all make attempt one easier and attempt one hundred worse. That was a real overstatement and it is corrected on logging.

**The deciding condition is frequency of return, and it is clean.** Not novelty, not complexity — **how often the same person comes back.**

- **Rarely, per person** — a signup, a government form, tax software, an annual report. There is no second visit to amortise learning against, so the intercept *is* the product.
- **Daily, same people** — a professional tool, an internal service, a care worker's shift app. Optimise the ceiling. **A tool that is instantly obvious and permanently slow is worse than one that takes a week and then flies** — and the people who evaluate it once will report the opposite, which is why professional software is routinely judged badly by reviewers who use it once.

**A third cross-source convergence, and this one is the same curve from the other end.** [`choose-boring-technology`](../../plugins/swe-assistant/skills/choose-boring-technology/SKILL.md) now carries McKinley's mastery curve — every tool feels awful early because you are discovering its problems, and switching then means never reaching mastery. That is the **adopter's** view. Principle 22 is the **builder's** view of the identical phenomenon, and it adds an obligation McKinley does not: if you know the dip exists, it is yours to design. Teams abandoning tools at the bottom of the curve is partly a symptom of products that never taught while being used. Both skills now cross-reference the other.

*(Running count of independent convergences in this reading: Sweller at principle 11, scaffolding at 19, the learning curve here. Three separate bodies of work arriving at material this repository already held.)*

**"Ambient learning while interacting" is principle 19's scaffolding again**, and it inherits the same requirement: **fading**. Support that cannot be dismissed caps the very ceiling it was added to raise. 19 and 22 are the same mechanism approached from opposite ends — 19 from *who cannot use this yet*, 22 from *how does anyone become fluent* — and they belong together in the section's cluster.

**On games as the reference.** Worth taking seriously rather than treating as colour: games are the domain that actually solved this, and they solved it by **teaching through play instead of through a manual** — capability introduced when it becomes needed, difficulty tracking growing competence. The engineering translation is **disclosure tied to demonstrated use** rather than a tour on first launch, which nobody reads and which is the failed-scaffold pattern in its most common form.

**Verdict:** `fold`, done on logging — [`first-run-experience`](../../plugins/swe-assistant/skills/first-run-experience/SKILL.md) gains the curve, the frequency-of-return condition, and a corrected opening claim; [`choose-boring-technology`](../../plugins/swe-assistant/skills/choose-boring-technology/SKILL.md) gains the cross-link to the builder's side of its mastery curve.

**Open question.** Is there a fourth measurement the principle omits — **retention after absence**? Returning to a tool after three months is a distinct case from first use and from daily use, it is extremely common in practice, and a design optimised for the daily user can be brutal for the returning one. Suspected to be a real gap in the three-metric model rather than something the book covers later.

---

### 23 — Don't just design for novices

**What it says.** Don't design only for first-time visitors. People who return often need more speed and more control to do more sophisticated things. These are power users, and it is worth understanding *how* they differ: sometimes it's speed (shortcuts), sometimes volume (batch actions, macros), sometimes control (deeper customisation, a settings panel). Almost every product needs both a novice path and an expert path, and the expert path should always be the **alternative, never the primary**: tucked away and easy to ignore, yet easy to find when needed.

**This is principle 22's ceiling, made concrete.** Principle 22 said that for frequent users you optimise the ceiling. Principle 23 names the three mechanisms for raising it: **speed, volume, control**. They are different needs, and confusing them builds the wrong thing. A settings panel does nothing for someone who needs to do one action 400 times.

**"Tucked away *and* easy to find" sounds contradictory. The resolution is a bridge, not a hiding place.** The classic form is Nielsen's *flexibility and efficiency of use* heuristic: accelerators the novice never notices, which speed up the expert. Best practice is a novice path that **teaches** the expert path. A menu item that shows its keyboard shortcut teaches that shortcut every time someone clicks it. This is principle 22's ambient teaching again: the path to expertise runs *through* the novice interface, not beside it.

**Prefer accelerators to a *mode*.** The book says "expert mode", and modes are a known hazard. Raskin's *The Humane Interface* and Tesler's long campaign against modes both rest on the same failure: someone acts as if they're in one mode while actually in the other. A mode toggle also splits the docs, the support answers, and the screenshots. Accelerators layered onto one surface avoid all of that. So the engineering reading is *one interface with optional fast paths*, not *two interfaces*.

**A fourth independent convergence: expertise reversal.** [`design-doc`](../../plugins/swe-assistant/skills/design-doc/SKILL.md) already cites Kalyuga's expertise-reversal effect: scaffolding that helps novices actively *hurts* experts. That is the empirical reason this principle exists. Novice support isn't neutral to an expert; it gets in their way. *(Running count: Sweller at 11, scaffolding at 19, the learning curve at 22, expertise reversal here.)*

**Collides with principle 22, and the frequency condition decides it.** "Never primary" assumes a mixed population, mostly novices with some experts. Principle 22's own condition reverses that for tools **used daily by the same people**: there, nearly everyone is the expert, and burying the fast path behind a novice surface optimises for a user who barely exists. [`operational-tools`](../../plugins/swe-assistant/skills/operational-tools/SKILL.md) already holds the right shape for that case, with a shared core, a CLI for power users and a UI for everyone else, both "the same correct behavior". So the rule is conditional: **never primary when most users are occasional; possibly primary when most users are daily.**

**Partial answer to 22's open question.** 22 asked whether *retention after absence* is a missing fourth measurement. 23 supplies part of the design answer: **keep the novice path intact.** Someone returning after three months is a temporary novice, and they fall back on it. A product that converted its novice path into the expert one strands them. The measurement question stays open; the design implication doesn't.

**Verdict:** `fold`, done on logging. [`first-run-experience`](../../plugins/swe-assistant/skills/first-run-experience/SKILL.md)'s learnability callout gains the speed/volume/control split, the bridge requirement, accelerators over modes, the frequency condition on "never primary", and the returning-user reason to keep the novice path.

**Open question.** What is the cheapest reliable evidence that an expert path is missing? Candidate: **workarounds.** Users scripting against the UI, exporting to a spreadsheet to bulk-edit and re-importing, or installing a browser extension to add shortcuts are all doing the power-user design themselves. If that's the signal, it's observable without telemetry, and it belongs in [`first-run-experience`](../../plugins/swe-assistant/skills/first-run-experience/SKILL.md) as a diagnostic.

---

### 24 — Make the choice easy

**What it says.** Choice is good, but too much of it stresses us out and slows decisions. The book attributes this to Hick's law and adds a limit: it applies to choices that don't matter much, not to choices with heavy consequences. So an interface should spend people's attention on the choices that matter.

**Two findings are merged here, and they have very different evidence.**

- **The Hick–Hyman law** (Hick 1952, Hyman 1953) is robust but narrow. It says *reaction time* grows with the **logarithm** of the number of equally likely options. The options must be familiar ones the person already knows, as in a known menu or keypad. It is about choosing fast among known options, not about stress, and the log is the important part: going from 8 to 16 familiar options adds one step, not eight. Unfamiliar options are a different case. People have to read them one at a time, so cost grows linearly. That makes *familiarity and ordering* a stronger lever than *count*.
- **"Too much choice stresses us out" is choice overload** (Iyengar & Lepper's 2000 jam study), and it is **contested**. Scheibehenne, Greifeneder & Todd's 2010 meta-analysis found a mean effect of roughly zero. Chernev, Böckenholt & Goodman (2015) found it does appear under specific conditions: complex option sets, hard decisions, people unsure what they prefer, and a goal of picking *the best one*. So it is a conditional effect, not a law, and it should be cited with its conditions.

**The book's limit is right, though the reason is different.** Hick does not stop at heavy decisions because they are heavy. It stops because it models fast reactions, not deliberation. The design point holds for its own reason: **for consequential decisions, cutting options takes away the user's ability to decide.** There, the job is to make comparison easy, not to shorten the list. So the deciding condition is the same one [`interface-tradeoffs`](../../plugins/swe-assistant/skills/interface-tradeoffs/SKILL.md) already uses for friction: **stakes and reversibility.** A cheap, reversible choice gets cut to a good default. A consequential, hard-to-reverse choice gets shown in full and laid out for comparison.

**This repository already practised the principle on two other surfaces.** [`configuration`](../../plugins/swe-assistant/skills/configuration/SKILL.md) says *"if every parameter requires a decision, the application is hostile"*. [`evolvable-apis`](../../plugins/swe-assistant/skills/evolvable-apis/SKILL.md) uses defaults *"to make a large API feel small"*. Principle 24 is the same move applied to the screen. This is coverage, not a fifth independent convergence: it is the same idea in three places, not three bodies of research arriving at it.

**The engineering reading the principle leaves out: every choice you remove is a default you made.** Defaults are powerful; Johnson & Goldstein's 2003 organ-donation study is the standard demonstration that most people keep whatever was preselected. So *"focus on the choices that matter"* immediately raises the question **who decided what matters.** Hiding the opt-out because it "doesn't matter" is exactly the case [`design-ethics`](../../plugins/swe-assistant/skills/design-ethics/SKILL.md) exists for, and its asymmetry test (who benefits from the default?) is the check. That skill already covers pre-checked boxes and opt-in defaults; the link is what was missing.

**Verdict:** `fold`, done on logging. [`interface-tradeoffs`](../../plugins/swe-assistant/skills/interface-tradeoffs/SKILL.md)'s *minimal versus rich* tension gains a paragraph on choice count: stakes decide whether to cut or compare, familiarity beats count, and every cut choice is a default owned under `design-ethics`.

**Open question.** For engineers, the most common version of this problem is probably not a UI. It is **configuration surfaces and CLI flags**, which grow one reasonable option at a time and never shrink. Is "how many knobs does this tool have" a form of [`software-entropy`](../../plugins/swe-assistant/skills/software-entropy/SKILL.md), and does that skill need an *option accretion* driver?

---

### 25 — Diverse teams create better solutions

**What it says.** Alternative perspectives are an advantage. Two pieces of evidence are offered: Lu Hong and Scott E. Page, quoted as finding that teams with differences in demographics, cultural identity, ethnicity, training and expertise find better solutions to complex problems than homogeneous teams; and McKinsey's 2015 report that companies in the top quartile for racial and ethnic diversity were 35% more likely to have financial returns above their national industry median. The author closes on bias rather than performance: what is acceptable today may be hurtful or discriminatory tomorrow, so designers should keep their biases in check and question their own assumptions.

**Both citations are weaker than the principle uses them for. Checked before logging, per the correction at principle 5.**

- **Hong & Page (PNAS, 2004) is a computational model, not a study of teams.** Its agents are search heuristics on an abstract problem landscape, and the diversity in it is *functional*: different heuristics. It says nothing about demographics, so the list in the book's quote is not what the paper modelled. The result is also disputed on its own terms. Thompson (*Notices of the AMS*, 2014) argued the mathematics was misapplied; Page (2015) and Singer (2019) replied. Grim et al. (*Philosophy of Science*, 2019) showed the result depends on the random landscape used: on smoother, arguably more realistic landscapes, groups of experts outperform diverse ones. The defensible reading is narrow: **groups whose members approach a problem differently can beat groups of the individually best, under some conditions.**
- **The McKinsey figure is correlational and did not replicate.** McKinsey describes it as a correlation, not a causal link. Its financial performance was measured in the years *before* diversity was measured, so causation could run either way. Green & Hand (*Econ Journal Watch*, 2024) reran the method on the S&P 500 and found no statistically significant relationship. McKinsey's company list is not public, so the replication could not use the same sample.

**The research that does address real teams says: small, conditional, and mostly about *how* people differ, not who they are.** The largest synthesis, Wallrich et al.'s 2024 registered-report meta-analysis (615 reports, 2,638 effect sizes), found the average relationships between team performance and demographic, job-related and cognitive diversity to be positive and statistically significant, but small. The effect was larger for complex, creative or innovative tasks, and the authors conclude that promises of widespread performance gains are not the strongest argument for diversity initiatives. An earlier meta-analysis, van Dijk, van Engen & van Knippenberg (2012), adds a measurement point. The common belief that demographic diversity hurts performance came largely from **subjective ratings**; on objective measures, it did not hold.

**So the performance case, as the book states it, overclaims, and the bias case is the stronger one.** It needs no business-return figure. A team shares assumptions and blind spots, and **a team cannot notice what none of its members can see.** This is the same mechanism already in [`interface-decisions`](../../plugins/swe-assistant/skills/interface-decisions/SKILL.md): a metaphor drawn *"from your own domain knowledge, your own generation, or your own culture may communicate nothing"* to the user, tested by *"could someone outside your team name what this icon does?"* Principle 25 generalises that test from icons to the whole product. It also extends the capability-axes thread from 18–21. Whoever is absent from the room is where the untested axes are: screen-reader use, a second language, low bandwidth, an unfamiliar cultural reference.

**Audience, as with the Inverse Conway Maneuver.** Early- and mid-career engineers rarely choose who is on their team. What they *can* choose is who sees the work before it ships: reviewers outside their own function, testers unlike the team, people closer to the users than the builders are. That is the actionable form, and it doesn't depend on settling the performance debate.

**On the closing line.** "What is acceptable today may be discriminatory tomorrow" is a claim about norms changing, not about team composition. Its engineering consequence is already in [`design-ethics`](../../plugins/swe-assistant/skills/design-ethics/SKILL.md): someone ships every default and label, and owns it, including after norms shift. No new material.

**Verdict:** `fold`, small, done on logging. [`interface-decisions`](../../plugins/swe-assistant/skills/interface-decisions/SKILL.md)'s metaphor section gains the general form, covering more than icons, plus the actionable step: put people unlike the team in the review and test loop. The performance citations are **not** carried into any skill; this note records why.

**Open question.** Is there a Conway-style mirror here? Conway says a system copies its organisation's *communication structure*. Does a product also copy its team's *shared assumptions*, in the defaults, examples and edge cases nobody thought to test? If so, it would explain why the blind-spot argument holds up while the performance argument doesn't, but it needs a source rather than an analogy before it goes anywhere.

---

### 26 — Context matters more than screen size

**What it says.** Screen size is only half the battle. What matters more is each device's context of use: when, where, why and how people reach the content. That has to be worked out before any designing starts, because there is no one-size-fits-all answer across devices. A system designed for context rather than screen size is more likely to feel appropriate and comfortable.

**Mostly already held.** *Context of use* was logged at principle 1 and folded into [`technical-design-process`](../../plugins/swe-assistant/skills/technical-design-process/SKILL.md) Step 3, with the attendant confirming a shift one-handed between tasks as its example. The *situational* end of the persona spectrum, as in one hand busy or bright sunlight, was logged at principle 18. Principle 26 restates both for the multi-device case. The two things it adds are below.

**1. Screen size is to context what age is to capability: a proxy.** This is the same move as principles 20 and 21, now applied to devices. Responsive design keys on viewport width because width is what the browser reports. Width doesn't tell you whether someone is on a train or on a sofa, in a hurry or settled in. **And the proxy fails in the other direction, too.** "Mobile means on the go, so give them less" produced the stripped-down mobile site. That fails everyone whose phone is their *only* device, who then cannot do the full task anywhere. This is the content-parity argument from the mobile-first literature: **the device tells you about input and space, not about intent.** Design for context, but don't *infer* context from the device. Treat it the way the capability-axes reading treats age: as a hint to verify, not a fact to design from.

**2. The engineering transfer: context sets backend requirements, not just layout.** The principle stays at the interface. For an engineer, the bigger consequences are underneath it:

| Context | What it requires of the system |
|---|---|
| Patchy or no connectivity (a client's home, a basement, a rural road) | Offline tolerance, queued writes, [`retry-and-backoff`](../../plugins/swe-assistant/skills/retry-and-backoff/SKILL.md) |
| A flaky network plus an impatient double-tap | [`idempotency`](../../plugins/swe-assistant/skills/idempotency/SKILL.md): the second submit must not create a second record |
| Interrupted mid-task | Persisted drafts and resumable flows, so the half-finished form survives being backgrounded |
| One hand, gloves, glare | Input-method support (target size, pointer vs touch), not just layout |

**None of these show up in a mockup at desk resolution, and all of them are expensive to add late.** That's the real reason the principle says to settle context *before* designing: it changes the architecture, not just the CSS.

**Verdict:** `fold`, small, done on logging. The context-of-use bullet in [`technical-design-process`](../../plugins/swe-assistant/skills/technical-design-process/SKILL.md) Step 3 gains both refinements: device is a proxy and not context, and context decides connectivity, interruption and input requirements, with links to `retry-and-backoff` and `idempotency`.

**Open question.** The capability-axes thread now has a matching *situational* axis set: connectivity, attention, hands, light, noise. Are these the same axes seen from the environment's side? A screen reader, a noisy room, and a captioned video all point that way. If they are, the cluster's eventual output is one axis list with three causes (permanent, temporary, situational), not two separate lists.

---

### 27 — Design for clumsy handling

**What it says.** *(Maintainer's summary; the book's detail was not captured.)* Design for people handling the product clumsily. Doing so helps more people.

**Maintainer's read: self-explanatory. Agreed, and so is the repository.** Every part of this is already held somewhere:

| Part of "clumsy handling" | Where it already lives |
|---|---|
| Missed and mis-hit targets: one hand, gloves, a moving bus, tremor | Principle 18's **persona spectrum**: its own touch example is one arm, a broken arm, a new parent holding a baby. Target-size numbers (WCAG 2.5.8, platform minimums) stay with the project, per the boundary recorded at 18 |
| The accidental tap on something destructive | [`interface-tradeoffs`](../../plugins/swe-assistant/skills/interface-tradeoffs/SKILL.md) and [`operational-tools`](../../plugins/swe-assistant/skills/operational-tools/SKILL.md): **remove the irreversibility rather than gating it**, through soft delete, delayed execution with cancel, expand-and-contract |
| Why a confirmation dialog doesn't save the clumsy tap | Principle 14's habituation finding (Böhme & Köpsell) and the undo-versus-confirm disagreement logged there |
| The double-tap on a slow network | [`idempotency`](../../plugins/swe-assistant/skills/idempotency/SKILL.md), linked from the context-of-use fold at 26 |

**The one thing worth naming: Norman's distinction between slips and mistakes.** A *mistake* is the wrong intention, carried out correctly. A *slip* is the right intention, carried out wrongly. Clumsy handling produces slips. That is why confirmations fail against it: the person *meant* to do the thing next to the one they hit, so they confirm on autopilot. Undo works because it acts after the slip becomes visible. This is the cleanest one-line reason for the undo-over-confirm position the repository already holds. Recorded here rather than folded, because the position doesn't change; only its name does.

**Unlike principle 18, the "helps more people" claim fully holds here.** At 18 the universal-benefit argument was flagged as fragile, because some accessibility work (screen-reader semantics) helps almost no one else. Motor tolerance is the opposite case. Bigger targets, more spacing, and undo help the permanent, temporary and situational ends of the spectrum alike, and everyone has a situational version: phone in one hand, coffee in the other. **So 27 is the place to make the spillover argument, and 18's caution says to make it here rather than everywhere.**

**Verdict:** `context`. No skill change. Fully covered; the slip/mistake distinction is the only new vocabulary, and it names an existing position rather than changing one.

**Open question.** None.

---

### 28 — Match the real world

**What it says.** Almost everything we design as an interface has a real-world counterpart, and people already know how to interact with that counterpart. So instead of looking at other websites for inspiration, take cues from the analog version of whatever you are designing. If the interaction model and design elements parallel the real world, the interface feels familiar and people are much more likely to understand it immediately.

**This is Nielsen's second heuristic,** *match between the system and the real world*. It is also principle 7's mechanism (borrow a mental model the user already holds) applied to interaction rather than iconography.

**It answers principle 7's open question.** Principle 7 asked whether its two omitted failure modes, *metaphors leak then expire* and *metaphors are culturally located*, would turn up in a later principle. This is the later principle, and from the summary it doesn't cover them. **They stand as this repository's own contributions.** They already live in [`interface-decisions`](../../plugins/swe-assistant/skills/interface-decisions/SKILL.md) (the floppy disk, and a referent drawn from "your own generation, or your own culture").

**"Instead of looking at other websites" collides head-on with Jakob's law.** That is also Nielsen: users spend most of their time on *other* sites, so they expect yours to work like those. Both cannot be the rule. **The resolution is to ask where *this user's* expectation actually formed.**

- **Generic interactions** (navigation, search, forms, pull-to-refresh, a shopping cart): the expectation formed in other software. For most users, digital convention *is* the real world now. The floppy disk is the proof: its analog referent is gone and the convention survives on its own.
- **Domain tasks** where the user's expertise was built offline (a paper shift sheet, a whiteboard rota, a clinician's chart, a workshop job card): the analog practice is the model they bring. Copying another app's pattern there swaps their expertise for someone else's guess.

**Copy the model, not the analog's limits.** Literal analog copying imports constraints the medium doesn't have: page-turning instead of search, one view of the data instead of several, paper-form field order kept for a printer that no longer exists, no undo because ink had none. The real-world match is meant to make the interface *understandable*, not to cap what it can do. Keep the structure people recognise, and drop the limitations that existed only because of paper.

**The engineering transfer: the heuristic is mostly about words.** Nielsen's version leads with *speak the users' language: words, phrases and concepts familiar to them, rather than system-oriented terms.* The engineer's most frequent violation isn't a bad metaphor. It is **the internal model leaking into the screen**: a status shown as `PENDING_SYNC`, a field labelled with its column name, an enum value used as a user-facing state, a record called by its table name. [`interface-copy`](../../plugins/swe-assistant/skills/interface-copy/SKILL.md) already requires errors "in the user's terms, not the exception name"; it applies to every label, not just errors. **And the cheapest place to fix it is upstream.** When the code's domain model already uses the users' words (DDD's *ubiquitous language*, in [`managing-complexity`](../../plugins/swe-assistant/skills/managing-complexity/SKILL.md)), every screen gets the right vocabulary for free. When it doesn't, every screen has to translate, and anything left untranslated leaks.

**Verdict:** `fold`, two small ones, done on logging.

- [`interface-tradeoffs`](../../plugins/swe-assistant/skills/interface-tradeoffs/SKILL.md), *familiar versus distinctive*: familiar *to what* (digital convention for generic interactions, analog practice for domain tasks), and copy the model, not the analog's limits.
- [`interface-copy`](../../plugins/swe-assistant/skills/interface-copy/SKILL.md): a practice for *the user's words, not the system's*, extending the error-message rule to every label and linking upstream to ubiquitous language.

**Open question.** For the maintainer's domain work, how do you find out *which* real world the users carry? Care workers who learned on paper and those who have only ever used apps hold different models of the same task. Is that a research question per product, or does it follow the capability-axes reading, with *where expertise was formed* as one more axis?

---

### 29 — Know when to break with convention

**What it says.** Nielsen is quoted as saying designers have a responsibility to meet people's expectations, standardise interfaces, and follow conventions at all times. The author's reply: *"No thanks."* There are many examples of broken conventions working and even raising engagement. Breaking convention can be good, but it must be **deliberate**, never accidental or done out of ignorance of the norm, and it must always consider the intended audience.

**Mostly held already, and the book's conditions match the repository's.** [`interface-tradeoffs`](../../plugins/swe-assistant/skills/interface-tradeoffs/SKILL.md) has two tensions for exactly this: *familiar versus distinctive* (decided by **is attention contested, and are your users captive?**) and *the expected solution versus the surprising one* (decided by **does it serve a need you have actually observed?**, bounded by MAYA). "Consider the intended audience" is the first test in different words. Principle 28 then 29 looks contradictory and isn't: 28 is the default and 29 is the exception, and that skill already holds both with a decider.

**The Nielsen side is a stronger position than "No thanks" answers.** His published heuristic is *consistency and standards*: users shouldn't have to wonder whether different words or actions mean the same thing, so follow platform conventions. That is a default, not a ban. Read that way, the disagreement shrinks to *who carries the burden of proof*. Nielsen puts it on the deviation, and the book's own condition, *deliberate and never out of ignorance*, does the same. The two positions are closer than the chapter makes them sound.

**"Higher engagement" is the weakest evidence offered, for two reasons.**

- **Whose metric is it?** Engagement is the product's number. A convention broken to raise it is the case principle 21's fold in `interface-tradeoffs` already tests: *whose interest does the friction serve?* Unfamiliarity is friction. If the break helps the user, it's design; if it only moves time-on-site, it's [`design-ethics`](../../plugins/swe-assistant/skills/design-ethics/SKILL.md).
- **Survivorship.** The breaks that worked become the examples. The ones that failed were quietly reverted and nobody wrote them up. "Many examples of it working" is what you'd see whether or not breaking convention usually works.

**The new part is the condition, and it has a name: Chesterton's fence.** *Don't remove a fence until you know why it was put up.* "Never out of ignorance of the norm" is exactly that test, and it makes the condition checkable: **before deviating, state the convention, what it does for users, and what you are giving up.** If you can't state it, you are breaking it out of ignorance, whatever it feels like. Conventions are rarely arbitrary. Most encode a lesson someone paid for: the cart at top right, the destructive button set apart, the back button that actually goes back.

**Verdict:** `fold`, small, done on logging. `interface-tradeoffs`' *familiar versus distinctive* gains the deliberate-break test (Chesterton's fence: name the convention, its job, and the cost before deviating) and the survivorship caution on engagement-based examples.

**Open question.** Chesterton's fence is at least as useful for *code* as for interfaces: the odd guard clause, the sleep nobody can explain, the config value with no comment. [`changing-legacy-code`](../../plugins/swe-assistant/skills/changing-legacy-code/SKILL.md) doesn't name it. Is that a fold this principle justifies, or does it need a code-side source first? Probably the latter: [`READING-LIST.md`](../READING-LIST.md) already lists *The Legacy Code Programmer's Toolbox*, which is the natural place to source it.

---

### 30 — Persuade, don't coerce

**What it says.** It opens with Victor Papanek (*Design for the Real World*, 1971), who ranked advertising as the phoniest profession, for persuading people to buy what they don't need, with industrial design close behind. The author extends the ranking: if advertising is first and industrial design second, UX design is third, because it mostly works for marketing and sales and often ends up building something addictive. Good UX designers are said to be emotionally intelligent, but Nozaki & Koyasu are cited for the dark side: emotionally intelligent people are also good at steering others toward their own interests. Gamification and social-media features are the examples. Clients often don't know there is another way, so it is the designer's responsibility to educate them and propose alternatives that don't exploit the user.

**Mostly held: this is [`design-ethics`](../../plugins/swe-assistant/skills/design-ethics/SKILL.md)'s territory, and the skill already covers it.** *Persuade versus coerce* is the line its tests draw. The **informed-user test** is the persuasion test: persuasion still works once the person fully understands what is being done to them, and coercion doesn't. The **asymmetry test** asks who benefits. "We mostly work for marketing" is the skill's *the specification is not a defence*. Principle 30 supplies a third source (after 5 and 14) for the same skill, not a new claim.

**The Nozaki & Koyasu citation is real but narrower than its use here.** It is a 2013 PLOS ONE study of trait emotional intelligence and how people behaved toward those who had *ostracised* them, not a study of designers or persuasion. Nozaki's own summary is that emotional intelligence is neither positive nor negative but helps people pursue their goals with others. The wider literature agrees on a small effect. A 2020 meta-analysis found self-reported ability EI positively correlated with non-prosocial emotional manipulation, at an effect size of about 0.10, and most studies find core EI *negatively* related to Dark Triad traits. **So it is a real effect, small, and not the strongest support for the point.**

**The stronger version of the point doesn't need the trait research: user research is dual-use.** The empathy the job asks for produces *knowledge* about what people want, fear, and can't resist. That knowledge can serve them or be used against them, whoever holds it and whatever their EI. Interview notes revealing that a user feels guilty cancelling are the input to both a respectful cancel flow and a guilt-trip one. That is a property of the research, not of the researcher's personality, and it's why the tests in `design-ethics` apply to the *use* of an insight, not to who had it.

**Two claims to carry with care.** "Addictive" is the book's word; clinically, *problematic use* is the safer term, and whether technology use is addiction in the clinical sense is still debated. "Oxytocin-based features" is pop neuroscience. The usual mechanism claim is variable reward, which is a behavioural description and doesn't need a hormone attached. Neither changes the design point; both would weaken an argument made to a sceptical stakeholder, which is exactly the audience `design-ethics` prepares you for.

**The new part is the last sentence: propose the alternative.** `design-ethics`' *Raising it* section reframes from ethics to risk, asks instead of accusing, and names a reversal condition. What it lacks is the move the book ends on: **bring a version that meets the business goal without the harm.** An objection costs the other person a decision; an alternative gives them one. Retention without a maze: a pause option, or a single skippable offer on the cancel step. Re-engagement without variable-reward notifications: a digest the user schedules. The book's point that clients often *don't know there's another way* is the reason this works. Many dark patterns are defaults copied from competitors, not decisions anyone made.

**Verdict:** `fold`, small, done on logging. `design-ethics` gains principle 30 as a source and a *bring the alternative* bullet in *Raising it*. The dual-use framing stays in this note; the skill's tests already act on use rather than intent.

**Open question.** The alternative only lands if it is credible on the business's own metric. Is there evidence that respectful retention (pause, easy cancel) retains comparably over time? There are regulatory reasons to think dark-pattern retention is getting more expensive (the commissioners' 2024 resolution already cited in the skill), but a measured comparison would make the alternative an argument rather than a hope. Worth a search before the next `design-ethics` revision.

---

### 31 — Design for passive attention

**What it says.** Not every interface needs constant interaction. Think about what value a device can offer when it is idle or simply part of the surroundings, and use that carefully, so it *adds to* the environment rather than taking it over.

**The established name is calm technology.** Weiser & Brown (Xerox PARC, *Designing Calm Technology*, 1995) separated the **centre** of attention, where we focus, from the **periphery**, which we're aware of without attending to it. Their argument was that good technology moves easily between the two. Amber Case's *Calm Technology* (2015) turned it into design principles, the central one being that technology should ask for the least attention it can. Principle 31's "add rather than overtake" is that principle.

**The engineering transfer is direct, and it's alerting.** Attention moves between three levels, and every signal a system emits lands on one of them:

| Level | Calm-technology term | Engineering form | Use when |
|---|---|---|---|
| Interrupt | Centre, forced | A page, a push notification, a modal | A human must act **now** |
| Queue | Moves to the centre when the person chooses | A ticket, an email, a badge count | A human must act **soon**, on their own schedule |
| Ambient | Periphery | A dashboard, a status colour, a log line | It's worth being *able* to know, not worth being told |

**Most alerting failures put a periphery signal on the interrupt level.** The CPU-at-80% page, the nightly batch job that "succeeded" by email, the dashboard metric someone wired to the pager "just in case". That is "overtaking the environment" in operations terms. Alert fatigue is the result: principle 9's Von Restorff collapse already logged against [`operator-playbook`](../../plugins/swe-assistant/skills/operator-playbook/SKILL.md), now with a cause. **The fix is usually not deleting the signal but demoting it** to the level its urgency deserves. That's why "fix it or delete it" (the skill's current rule) is missing an option: *move it*.

**Unix's rule of silence is the same principle from 1978.** A program with nothing surprising to say should say nothing. A successful run is ambient by default. It shows up in the log and the exit code, not as output demanding a reader.

**For user-facing products, the same three levels govern notifications.** Every push notification draws on attention the user didn't offer. If it could have been a badge, it should have been. This overlaps principle 30, since notifications are the most common place engagement metrics overtake the user's interest. [`design-ethics`](../../plugins/swe-assistant/skills/design-ethics/SKILL.md)' asymmetry test applies unchanged.

**Verdict:** `fold`, small, done on logging. [`operator-playbook`](../../plugins/swe-assistant/skills/operator-playbook/SKILL.md)'s *alerting that's actionable* bullet gains the three levels (page, ticket, dashboard) and *move it* as the third option beside fix and delete.

**Open question.** Ambient displays have a design discipline of their own, glanceability: state readable in about a second from across a room, through colour and position rather than numbers. Team wall dashboards almost never meet it, and they are usually dense grids of time-series. Does [`metrics`](../../plugins/swe-assistant/skills/metrics/SKILL.md) need a callout on *dashboards as ambient displays*, or is that product-specific enough to stay out? Leaning out, unless it comes up in practice.

---

### 32 — Know the purpose

**What it says.** It opens with Dieter Rams: products that fulfil a purpose are tools, not decoration or art, so their design should be neutral and restrained and leave room for the user. The author's point: people use a digital product with a goal in mind and want to reach it as quickly as possible. Whatever the product, users should be able to complete the task they came for quickly and easily.

**The quote is from Rams's fifth principle, *good design is unobtrusive*, and Rams scoped it in his first clause.** It applies to "products fulfilling a purpose". The chapter's "regardless of the product" drops that qualifier, and the dropped part matters:

- **Not every visit has a goal in mind.** Browsing, exploring, and reading to see what's there are a different mode. Information-foraging theory (Pirolli & Card) models people *following scent* rather than executing a known task. "As quickly as possible" is the wrong objective there; *find the next promising thing easily* is the right one.
- **Some products aren't tools.** Games, art, and much of social media are used for the experience itself, so finishing faster isn't the point.

The defensible version keeps Rams's condition: **when the user arrives with a task, the task is the purpose, and everything else is in its way.**

**It also corrects principle 7's flagged source bias, from inside the book.** Principle 7 noted that Pereyra's examples skew to expressive consumer showcase work. Rams's *neutral and restrained* is the opposite stance, and it's the right default for the operational, internal, and care-delivery software this repository is mostly used for. That matches [`interface-tradeoffs`](../../plugins/swe-assistant/skills/interface-tradeoffs/SKILL.md)' existing decider for *familiar versus distinctive*: captive users in tools gain little from standing out.

**The collision worth recording is with the metric.** "As quickly as possible" means that for a tool, **less time in the product is success.** Engagement metrics such as time on site, session length, and screens per visit read the same outcome as failure. That's the tension principles 30 and 31 kept running into, now with its cleanest statement: **choose the metric by the purpose.** For a tool, measure *task success*: completion rate, time to complete, error and abandonment rate. This is the *T* in Google's HEART framework (Rodden, Hutchinson & Fu, CHI 2010: Happiness, Engagement, Adoption, Retention, Task success), whose companion method, *Goals → Signals → Metrics*, is this principle as a measurement procedure. Start from the purpose, then decide what would show it's being met, then count that.

**Speed is the default objective, not the only one.** For consequential tasks such as consent, committing to a shift, or anything hard to reverse, principle 14's friction wins: *quickly* gives way to *correctly*. Already held in `interface-tradeoffs`; noted so this entry isn't read as overriding it.

**Engineering transfer.** For an engineer, "know the purpose" is the problem statement that [`technical-design-process`](../../plugins/swe-assistant/skills/technical-design-process/SKILL.md) already puts first, so nothing to add there. What's missing is measurement. [`metrics`](../../plugins/swe-assistant/skills/metrics/SKILL.md) covers operational metrics (counters, histograms, SLOs) and says nothing about whether users accomplished what they came for. A latency SLO can be green while the task fails.

**Verdict:** `fold`, **done at the section boundary** (held during the routing research, then applied). [`metrics`](../../plugins/swe-assistant/skills/metrics/SKILL.md) gains a short callout, *operational health is not task success*: name the user's task, measure completion, time, and abandonment for it, and don't read low time-on-site as failure in a tool. HEART's Goals → Signals → Metrics is the procedure. Held because the routing outcome may change how skills and their scope are drawn.

**Open question.** Is task-success instrumentation in scope for an engineering assistant, or is it product analytics that belongs to a PM? In small teams like the maintainer's, the engineer who builds the flow is usually the only one who could add the completion event, so it's probably in scope. Settle it with the fold.

---

### 33 — Interrupt only when necessary

**What it says.** Citing Harvard Business Review, the chapter says we are interrupted every 6 to 12 minutes by something that doesn't need immediate attention. Gloria Mark (UC Irvine) found it takes an average of about twenty-five minutes to return to the original task after an interruption, and that people usually don't go straight back; they do other things first. The analogy is a waiter: diners dislike being interrupted mid-conversation, and they also dislike being ignored and having to flag someone down. A good waiter watches the table and can be summoned with a nod. Digital interruptions should work the same way: relevant, only when needed, delivered appropriately. If everything is important, nothing is, so first ask whether the information is worth interrupting someone for at all.

**The Mark figure is real and widely misread, including in this repository.** Mark, Gonzalez & Harris (CHI 2005) shadowed managers, analysts and software developers. Of interrupted work resumed the same day (about 77%), the average delay was **25 min 26 s**, with more than two other activities in between. Externally interrupted work came back sooner (22 min 37 s) than **self-interrupted** work (29 min 1 s). What it measured is *time until the person picked the task back up*, not *time to regain concentration*. It's a chain of other tasks, not 25 minutes of recovery. [`asking-for-help`](../../plugins/swe-assistant/skills/asking-for-help/SKILL.md) said *"15–25 minutes to fully re-enter flow"*, which is the common misreading. **Corrected on logging** (a factual fix, not a held fold).

**The HBR "every 6 to 12 minutes" figure couldn't be traced to a primary source.** The nearest primary numbers are Mark's own: about **3 minutes** on any single event before switching, and roughly **10–12 minutes** within a broader working sphere. The book's figure is probably a paraphrase of those. Recorded as unverified; not carried into any skill.

**The finding the chapter leaves out is the more useful one: interruption doesn't mainly cost quality, it costs stress, and it breeds self-interruption.**

- Mark, Gudith & Klocke (CHI 2008), in a lab study, found people completed interrupted tasks **faster**, with no difference in quality. They compensate by speeding up, and pay for it in stress, frustration, time pressure and effort. So "the work still got done" is not evidence that interruptions are harmless.
- In Mark's later fieldwork, **44% of interruptions were self-initiated**, many following an external one. A product that interrupts often doesn't just cost the moment; it trains the checking habit. That makes "if everything is important, nothing is" a claim about **habit**, not just signal-to-noise.

**The waiter is principle 31's three levels, in a restaurant.** *Keeps an eye on the table* is the ambient level: state is visible without being pushed. *Summoned with a nod* is pull: the user initiates and gets an immediate response. *Arrives with the food* is the rare justified interrupt. The engineering form (page, ticket, dashboard) is already folded into [`operator-playbook`](../../plugins/swe-assistant/skills/operator-playbook/SKILL.md). Principle 33 adds **timing**, which 31 didn't cover: when an interruption is justified but not urgent, deliver it at a natural break (end of a task, between steps), not in the middle. Interruptions at task boundaries cost less than mid-task ones, which is the HCI breakpoint literature.

**The engineer's most frequent interruption isn't a notification. It's a colleague.** The DM "quick question", the review request pinged directly, the @here. `asking-for-help` already holds the right shape: don't interrupt, prefer multicast and async, batch questions. Mark's data adds two refinements. Externally triggered interruptions come back sooner than self-triggered ones. And the stress cost means a sharp interrupt can cost the other person even when they handle it well.

**Verdict:** `context`, plus one **correction applied**. The design content is held by principle 31's fold and `asking-for-help`. The breakpoint-timing point is recorded here and is a candidate for the routing-held batch if a notification-design surface ever gets a skill.

**Open question.** Notification batching (digests, scheduled summaries, "deliver at the next breakpoint") is now supported by three entries: 30's *bring the alternative*, 31's levels, and 33's timing and habit evidence. Is that enough for a short callout in [`interface-tradeoffs`](../../plugins/swe-assistant/skills/interface-tradeoffs/SKILL.md) on *when to interrupt a user*? Decide with the held folds after the routing research.

---

### 34 — Make notifications valuable

**What it says.** Notifications are needed and genuinely help, but only if they're useful. A valuable notification anticipates moments that might confuse the user, because it knows what they are trying to achieve, and it understands how urgent and important the message is. Before sending one, check whether the information really matters or rests on an assumption about the user's needs. So notifications must be designed early, not added as an afterthought. Less is more: send too many and people learn to ignore them, and then miss the ones that matter. The test is always: *is this actually helpful to this user at this exact moment?* If not, don't send it.

**Third in a cluster: 31 (passive attention), 33 (interrupt only when necessary), 34 (make notifications valuable).** 31 supplied the levels (interrupt, queue, ambient), 33 the cost and timing evidence, and 34 the **value test**. Together they're one argument: an interruption is justified only by value to *this user, now*, delivered at the lowest level that still works, at a natural break.

**Two things 34 adds that the other two don't.**

- **Value depends on the user's goal, not the topic.** "Knows what the user is trying to achieve" is a higher bar than "the event is relevant to them". A shipment-delayed notification is relevant to everyone who ordered. It's *valuable* to the person who needs it by Friday. This is the same gap as keyword versus intent, below.
- **Design it early, because notifications are a system, not a message.** An event taxonomy (what can happen), a level per category (31's three), per-category user preferences, deduplication and collapsing ("3 new comments", not three pushes), rate limits, quiet hours, and a delivery-time rule (33's breakpoints). Retrofitting these after every feature has wired its own `send()` call is the expensive version. **The engineering form of "not an afterthought" is one notification service with a category registry, rather than direct calls scattered through the codebase.** Same shape as alert routing being defined with the service, already in [`operator-playbook`](../../plugins/swe-assistant/skills/operator-playbook/SKILL.md).

**The stakes the chapter understates: the channel can be taken away.** "Conditioned to ignore" is the mild outcome. The severe one is that the user revokes permission at the OS level, mutes the app, or uninstalls it, and then *every* future notification is lost, including the critical ones. A low-value notification spends a shared, revocable budget. That turns "less is more" from taste into risk management.

**It also gives the measurement.** The health metric for notifications is **acted-on rate per category** (opened, or acted on, versus dismissed), plus opt-out and permission-revoke rates. A category that's almost never acted on is training users to ignore the ones that are.

**This principle describes the swe-assistant router's own failure exactly.** The router's injected suggestion is a notification to the model: *consider skill X*. The December usage review measured it. It fired on **37% of prompts**, and the suggested skill was used **1.5%** of the time. It was matching on **topic** ("artifact", "dashboard", "UI"), not on **what the user was trying to achieve**. By this chapter's account, the 98.5% that were ignored also taught everyone to ignore the 1.5%. The value test (helpful to this user, at this moment, given their goal) is the design criterion the routing research should be judged against, and acted-on rate is the metric to judge it by. Passed to that work.

**Verdict:** `fold`, **done at the section boundary**: a callout in [`interface-tradeoffs`](../../plugins/swe-assistant/skills/interface-tradeoffs/SKILL.md), *when to interrupt a user*: the value test, the three levels, breakpoint timing, the revocable channel, acted-on rate as the health metric, and a notification service with categories rather than scattered sends. The cluster now has three supporting entries, so the fold is justified; held only on the routing outcome.

**Open question.** None new. The routing question this raises is already being researched.

---

### 35 — Minimize form input

**What it says.** Filling in forms is annoying, and every added field lowers conversion; the more mandatory fields, the fewer people finish. Ask only for what you really need, because filling in a form is a favour the user does you. Clients should also ask whether they need the data at all. Often it's collected for a grand future feature, then sits unused, decaying or waiting to be stolen. When a form is needed, it should be: ordered logically, clearly labelled, with related information grouped, sensible defaults, keyboard and thumb input both considered, autocomplete wherever possible, and only what's needed. And make sure there's a plan for all that data.

**The conversion claim is directionally right; count is a proxy.** What lowers completion is perceived **effort and risk**: a field the user has to look something up for, or one that feels intrusive (phone number, date of birth, income), costs far more than an easy one. Ten trivial fields can beat four hard ones. So the useful test isn't "how many fields" but **"which field would make someone stop?"** Recorded as a refinement, not a dispute.

**The engineering transfer is the stronger half, and the repository has nothing on it: data minimisation.** The book frames unneeded data as a UX cost and a theft risk. In much of the world it is also a **legal obligation**:

- Canada's **PIPEDA** fair information principles include *identifying purposes* (say why before you collect) and *limiting collection* (collect only what that purpose needs). *Limiting use, disclosure and retention* means keeping it only as long as the purpose requires.
- The **GDPR** names the same two duties: *data minimisation* and *storage limitation* (Art. 5(1)(c) and (e)).
- Health data raises the bar. HIPAA's *minimum necessary* standard and Ontario's PHIPA limit on collecting more than is reasonably necessary both apply directly to the maintainer's care-delivery work.

"Let's make sure there's a plan for that data" is, in regulatory terms, *a documented purpose, limited to that purpose, with a retention end*. The "grand plan for a feature one day" is exactly the collection these principles disallow.

**And every field is a long tail of engineering work, not one input.** A column, a migration, validation, an entry in access-request exports, a deletion path, a retention job, a place it must be redacted from logs, and breach scope if it leaks. **Data you never collect can't leak, needs no migration, and never appears in a subject-access request.** That's the engineer's argument to a client who wants "just one more field": it costs the user a moment and costs the system for years.

**The form checklist has direct implementation forms worth carrying.**

- *Autocomplete*: the HTML `autocomplete` attribute with the standard tokens (`email`, `postal-code`, `tel`, `one-time-code`, and so on) lets the browser and password managers fill fields, which is most of the saving.
- *Thumb input*: the correct `type` and `inputmode` bring up the right mobile keyboard (numeric for codes, email keyboard for addresses). It's the cheapest mobile form fix there is.
- *Defaults*: per principle 24, every default is a decision made for the user, owned under [`design-ethics`](../../plugins/swe-assistant/skills/design-ethics/SKILL.md).
- *Clear labels*: principle 28's user-words rule, already in [`interface-copy`](../../plugins/swe-assistant/skills/interface-copy/SKILL.md).
- Validation messages: [`input-validation`](../../plugins/swe-assistant/skills/input-validation/SKILL.md) and `interface-copy`'s three jobs for errors.

**Verdict:** `fold`, **done at the section boundary**. [`evolvable-data`](../../plugins/swe-assistant/skills/evolvable-data/SKILL.md) gains a short *before adding personal data* check: name the purpose, whether the purpose needs it, the retention end, the deletion path, and the redaction point. Link it to the jurisdiction note in `design-ethics` rather than restating the law. This is the first entry in the book to expose a genuine **gap** rather than a refinement: nothing in the 50 skills says *don't collect it*.

**Open question.** Is data minimisation better placed in `evolvable-data` (where columns get added) or in [`technical-design-process`](../../plugins/swe-assistant/skills/technical-design-process/SKILL.md) (where features get scoped)? The decision to collect is made at scoping and implemented at the schema, so probably both: a question at scoping, a check at the schema. Settle it with the consolidation the routing research proposes, since that may merge these skills anyway.

---

### 36 — Little time, little design

**What it says.** There are many reasons to choose a minimalist design. One of them is time: the right solution is often the simplest idea, and constraining the design process saves time. Fewer elements and features mean faster design and build, which matters a great deal when time is short.

**It adds a third reason to choose minimal, and it isn't a user reason.** [`interface-tradeoffs`](../../plugins/swe-assistant/skills/interface-tradeoffs/SKILL.md) decides *minimal versus rich* by **what the user risks**: bouncing (choose minimal) or forgetting you (rich can earn its cost). Principle 36's reason is **the team's delivery time**, a project constraint. That's legitimate, but it should be **named as what it is**. "We went minimal because it's better for users" and "we went minimal because we had two weeks" lead to different follow-ups. The first is settled. The second is a debt to revisit when time allows, and only if the user case for richer ever applied.

**"The simplest idea" and "the fastest to build" are different things.** Hickey's *simple versus easy*, already folded into [`managing-complexity`](../../plugins/swe-assistant/skills/managing-complexity/SKILL.md) and [`choose-boring-technology`](../../plugins/swe-assistant/skills/choose-boring-technology/SKILL.md), applies directly. Time pressure reliably produces the **easy** solution, the one nearest to hand, and only sometimes the **simple** one, the one with the fewest entangled parts. Simplicity usually costs *more* thinking time. Pascal apologised for a long letter because he hadn't had time to make it shorter. So the claim holds for **scope** (fewer features take less time) and not for **design quality** (the simplest structure isn't the quickest to find).

**The trap the principle doesn't name: under time pressure, the cuts land on the invisible states, not the features.** The happy path ships. The error, empty and loading states, the accessible version, the slow-network behaviour and the undo don't, because nobody demos them. That is exactly the material principles 18, 26, 27 and 30 established as the floor. **Cut breadth, not depth:** ship fewer features, each with its states complete, rather than every feature with only its happy path. Minimal should mean *fewer things, finished*, not *the same things, half-built*.

**The engineering form is a known planning method: fixed time, variable scope.** Basecamp's *Shape Up* (Singer, 2019) calls the time budget the **appetite**. Decide how much time a problem is *worth* before designing, then shape a solution that fits it. That is a stronger version of "little time, little design", because the constraint is **chosen up front**, not discovered at the deadline. It also sets the order. Time is fixed first; scope flexes to fit it. Quality isn't on the list of things that flex. [`agile-planning`](../../plugins/swe-assistant/skills/agile-planning/SKILL.md) has time-boxed spikes but no appetite-first framing for feature work.

**Verdict:** `fold`, **done at the section boundary**: an *appetite before design* paragraph in [`agile-planning`](../../plugins/swe-assistant/skills/agile-planning/SKILL.md) Step 5. It would cover: set the time budget first; flex scope, never the states; and record "minimal for time" as a revisitable decision, not a settled one.

**Open question.** Is "cut breadth, not depth" checkable? A definition of done that lists the required states (error, empty, loading, keyboard and screen reader, slow network) would make it so, and stop time pressure from silently removing them. Does that belong in a skill, or is it team-specific enough to stay out?

---

### 37 — Rules are meant to be broken

**What it says.** High usability matters for sites and interfaces where people are trying to complete a task. But to encourage play or experimentation, something that deliberately breaks usability rules, even an intentionally anti-user-friendly design, can increase engagement. Before breaking things, know the norm. The chapter then lists Jakob Nielsen's ten usability heuristics.

**Mostly held, from two directions.** The *condition* is principle 29's (break deliberately, never out of ignorance: Chesterton's fence, folded into [`interface-tradeoffs`](../../plugins/swe-assistant/skills/interface-tradeoffs/SKILL.md)). The *scope* is principle 32's (Rams's "products fulfilling a purpose"; play and art aren't tools). Principle 37 is where the book states that exception outright. The "increases engagement" evidence carries 29's caution unchanged: engagement is the product's metric, and the cited successes are survivors.

**The distinction the chapter misses: make the *activity* hard, not the *interface*.** Games are the strongest example of deliberate difficulty, and good games are among the most *usable* software there is. Controls respond immediately, feedback is constant, state is always visible, and failure is cheap and reversible (respawn, retry). The challenge lives in the **task**, which is designed, tuned and fair. It doesn't live in the **controls**. An unresponsive button doesn't make a game better; a hard boss does. So for play and experimentation, the rule to break is usually *"make the task easy"*, not *"make the interface work"*. Truly anti-usable art sites exist and are legitimate as art. They are the narrow case, not the template for "encourage play".

**Accessibility doesn't move just because the rules do.** Breaking usability for play tends to fall first on people who were already at the edge of being able to use it: no keyboard path, motion with no pause, meaning carried only by colour. Principle 18's floor, *who can't use this at all*, still applies to experimental work. The test is whether the experience is **difficult for everyone in the same way** (a designed challenge) or **impossible for some people** (an exclusion).

**The ten heuristics, mapped to where this repository already holds each.** The list is worth recording once, because the book has now covered almost all of it piecemeal:

| Nielsen heuristic | Held by |
|---|---|
| 1. Visibility of system status | Principle 13 (feedback quickly), 31 (ambient level) |
| 2. Match between system and the real world | Principle 28: [`interface-tradeoffs`](../../plugins/swe-assistant/skills/interface-tradeoffs/SKILL.md), [`interface-copy`](../../plugins/swe-assistant/skills/interface-copy/SKILL.md) |
| 3. User control and freedom | Principles 14 and 27: undo over confirm; remove irreversibility |
| 4. Consistency and standards | Principles 28 and 29: Jakob's law versus deliberate breaks |
| 5. Error prevention | Principle 27: slips versus mistakes; [`operational-tools`](../../plugins/swe-assistant/skills/operational-tools/SKILL.md) guardrails |
| 6. Recognition rather than recall | **Not explicitly held.** Partly in 23 (a menu shows its shortcut) |
| 7. Flexibility and efficiency of use | Principle 23: accelerators on one surface |
| 8. Aesthetic and minimalist design | Principles 11, 12, 24, 36; [`rationing-attention`](../../plugins/swe-assistant/skills/rationing-attention/SKILL.md) |
| 9. Help users recognise, diagnose and recover from errors | [`interface-copy`](../../plugins/swe-assistant/skills/interface-copy/SKILL.md), errors' three jobs |
| 10. Help and documentation | [`first-run-experience`](../../plugins/swe-assistant/skills/first-run-experience/SKILL.md) |

**The one real gap is heuristic 6, recognition rather than recall.** Showing options beats making people remember them: recent items, visible commands, autocomplete, and not asking someone to retype what the system already knows. It has a direct engineering form that matters for operator tooling. A CLI that needs a memorised incantation is all recall; one with tab completion, `--help` that shows examples, and a "did you mean" is recognition. [`operational-tools`](../../plugins/swe-assistant/skills/operational-tools/SKILL.md) already prefers self-describing APIs and CLIs, which is the same idea without the name.

**Verdict:** `context`. No skill change. Covered by 29 and 32. The new material (activity versus interface difficulty, the accessibility floor in experimental work, and the heuristic map) is recorded here. Heuristic 6 is noted as the one gap, with `operational-tools` as its natural home if it's ever folded.

**Open question.** The heuristic map shows the book's first 37 principles have rebuilt Nielsen's list almost in full. Is that worth saying in the eventual write-up of this book, *a hundred principles, of which ten carry most of the usability content*? Or is it unfair to a book whose other principles (ethics, inclusion, attention) are outside Nielsen's scope? Probably the latter, but worth checking at the end.

---

## Empathize — what the section produced

*Written at the section boundary, per the build rule. The Empathize section ran principles 18–37.*

**No new skills.** This was deliberate. The December usage review found 24 of 50 skills never invoked, and stage 2 of the routing plan aims to consolidate toward 10–12 situational skills. Adding skills now would work against that. Two candidates are recorded for stage 2 to place:

| Candidate | From | Why it's a real gap |
|---|---|---|
| Authentication and account lifecycle | 20 | Account friction is real, but the fix is a better mechanism (passkeys, trusted-contact recovery), not weaker rules; no skill covers authentication at all |
| Data minimisation | 35 | The only principle in the section to expose something **no skill said at all**: *don't collect it* |

**Folds completed during the reading:** `input-validation` (19), `interface-tradeoffs` (21, 24, 28, 29), `first-run-experience` (22, 23), `interface-decisions` (25), `technical-design-process` (26), `interface-copy` (28), `design-ethics` (30), `operator-playbook` (31).

**Folds completed at the boundary** (held during the routing research):

- `metrics`: *Operational health is not task success* (32)
- `interface-tradeoffs`: *When to interrupt a user* (31, 33, 34)
- `evolvable-data`: *Before adding personal data* (35)
- `agile-planning` Step 5: *appetite before design*, cut breadth not depth (36)

**One correction:** `asking-for-help`'s interruption figure (33). "15–25 minutes to re-enter flow" was a misreading of Mark et al.'s *time until resumed*.

**Three judgments worth recording.**

**The section's strongest thread was capability, not demographics.** Principles 18–21 and 26–27 kept replacing a demographic proxy (age, device, ability label) with the capability that actually matters (vision, dexterity, attention, connectivity, literacy, where expertise was formed). The open question at 26 still stands: these may be one list of axes with three causes (permanent, temporary, situational). If stage 2 ever builds an inclusion skill, that list is its spine.

**The book's citations needed checking more often than in Consider.** Hong & Page (25) is a computational model, McKinsey (25) didn't replicate, choice overload (24) is contested, Nozaki & Koyasu (30) is narrow, the HBR figure (33) couldn't be traced, and the Mark figure (33) is widely misread. In every case the *design point* survived on better evidence. The rule from principle 5 (check before logging) earned its keep here.

**The section described the plugin's own failure before the data did.** Principles 31, 33 and 34 (passive attention, interrupt only when necessary, make notifications valuable) are a precise account of why the keyword router failed: 37% fire rate, 1.5% followed, matched on topic rather than goal. The value test from 34 became the design criterion for its replacement, the session-start protocol shipped in 0.3.0.

**Outstanding from this section:** none blocking. Open questions carried forward: retention after absence as a fourth learnability measure (22); option accretion as a driver of `software-entropy` (24); the team-assumptions mirror (25); a checkable definition of done for required states (36).

---

## Define

### 38 — Choose the right client

**What it says.** Say no when you have to, and watch a client's behaviour early in the project for signs of trouble. Do they take forever to answer emails, or are they hard to pin down? Are they overly concerned with fees? Do they understand and respect the UX process? Does the project matter to them? Are they open to new ideas and to change, and innovative themselves? Do you like them? When a bad client slips through anyway, ask what made it bad, why the problem arose, what could have prevented it, and what to carry forward. It closes on Tolstoy: *"All happy families are alike; each unhappy family is unhappy in its own way."*

**Most engineers don't choose their client, but they do choose what they say yes to.** The agency framing doesn't transfer directly: an employed engineer can't turn away a product manager. What does transfer is everything below that level. Which project to volunteer for, which request to accept as scoped, which team to join, which stakeholder to build a design around. The checklist reads as a list of **project risk signals**, and each has an engineering form:

| Client signal | What it predicts in an engineering project |
|---|---|
| Slow to answer, hard to pin down | **Decision latency.** Every open question waits on them, and the schedule slips by their response time, not your build time |
| Fixated on cost | Scope fights, and quality is the first thing traded away (principle 36's cut-the-states trap) |
| Doesn't respect the process | Design review and testing get skipped "this once", every time |
| Doesn't care about the project | No one to make the hard call, and no one to defend the work when priorities shift |
| Closed to new ideas or change | The first plan is the only plan, even after evidence says otherwise |

Most of these are about **access to decisions**, not personality. A stakeholder who is slow, absent or indifferent can't resolve ambiguity. [`technical-design-process`](../../plugins/swe-assistant/skills/technical-design-process/SKILL.md) asks stakeholders what problem they perceive, and separates them from users, but it never asks who *decides*. So the real early test is mechanical: *when we need a decision, who makes it, and how fast?* If the answer is "unclear" or "weeks", that is the risk to raise before committing, whatever anyone's manner.

**"Do you like them?" is the one signal that needs a guard.** Liking matters for a long engagement, and the book is right to count it. It's also the signal most open to **affinity bias**: we like people who resemble us, and "I don't like them" can be the label on a difference in style, background or seniority rather than a real risk. Use it as a prompt to ask *what specifically* would make the work hard, and act on the answer, not the feeling.

**The four retrospective questions are good, but the first one points at the wrong thing.** *"What is it that made them bad?"* frames the client as the cause. The other three (why it arose, how to prevent it, what to carry forward) are already the shape of a blameless review, the same one [`incident-response`](../../plugins/swe-assistant/skills/incident-response/SKILL.md) and [`team-rituals`](../../plugins/swe-assistant/skills/team-rituals/SKILL.md) use. Asked blamelessly, the first question becomes *what about the engagement went wrong*. That usually turns up something you controlled: a missed early signal, a scope nobody wrote down, a process the client was never shown. "Bad client" is often the name for a mismatch that both sides could have caught at the start.

**Tolstoy's line has a name and a useful reading.** Jared Diamond called it the **Anna Karenina principle** (*Guns, Germs, and Steel*, 1997): success needs *every one* of several conditions to hold, so failure can come from *any* of them, which is why failures look so varied. Applied here, the checklist isn't a score to total. A project with a sharp, engaged, open stakeholder can still fail on one missing condition, such as nobody with authority to decide. Each item is a **necessary condition**, so look for the one that's absent rather than averaging the rest.

**Verdict:** `context`. No skill change now. Most of the working parts are held already: blameless review in `incident-response` and `team-rituals`, and choosing projects for growth in [`growth-self-check`](../../plugins/swe-assistant/skills/growth-self-check/SKILL.md). Recorded here: the risk-signal table, the affinity-bias guard, the blameless rewording of the first question, and the necessary-conditions reading.

**Open question.** "When we need a decision, who makes it, and how fast?" is cheap to ask and predicts a lot, and checking the skill text shows it isn't there: `technical-design-process` covers what stakeholders perceive, not who owns the call. That makes it a real gap, but a one-line one. Should it go into the stakeholder step now, or wait for stage 2's consolidation so it lands in whichever skill survives? Leaning wait, since stage 2 may merge that skill.

---

### 39 — Be a good detective

**What it says.** The first job in the design process is working out what the client is trying to achieve. Send questions before the kickoff: the roles of the people on the project, the target audience, competitors, where they think they need to do better, how they handle updates today, what they'd love if time and money weren't an issue, and who signs off on the work. Then hold a long kickoff (four hours) to go through the answers, clarify requirements, review existing design documentation, understand current workflows, find out what they know about their customers' needs, and brainstorm how to help users reach their goals. Afterwards, write up everything learned around **one clear problem statement**, the project's North Star. The designer's job throughout: make people comfortable, ask the right questions, read between the lines, follow the right hunches.

**The core is already held.** [`technical-design-process`](../../plugins/swe-assistant/skills/technical-design-process/SKILL.md) Step 3 asks stakeholders what problem they perceive, synthesises one problem statement with no solution in it, and circulates it before any design. That is the North Star, with the same instruction to write it down. The skill also separates the people who commission, use and operate the work, which covers the "roles" question. What the chapter adds is a concrete question list and a sequence: **questions in writing first, meeting second, document third.** That order is good engineering practice too. Written questions give people time to find real answers, so the meeting is spent on the disagreements, not on reading.

**"Who will sign off on the work?" answers principle 38's open question.** Two principles in a row have pointed at the same gap: `technical-design-process` asks what stakeholders perceive but never who owns the decision. 38 reached it from the risk side (a slow or absent decision-maker sinks the schedule); 39 puts it on the first question list, before any work starts. Two independent hits make it a confirmed candidate for stage 2, not a maybe.

**"How do they handle updates today?" is the maintenance question in disguise.** For engineering work it becomes *who runs this after launch, and with what?* A design that the client's team can't update is a handover failure, decided at kickoff, not at launch. The skill's "people who operate it" group covers this in principle; the chapter's version is sharper because it asks about the current workflow, which is evidence, rather than intentions.

**"If time and money weren't an issue" is a good question with one trap.** It separates what the client *wants* from what they think they can *afford*, and the unconstrained answer often shows the real goal underneath the requested feature. The trap is expectation: once said out loud, the dream version can become the benchmark the real project is judged against. Label it clearly when asking ("this isn't a commitment, it's to understand the goal") and record it as goals, not scope.

**"What they know about their customers" deserves one follow-up: *how do you know?*** Clients state beliefs about their users with the same confidence whether they come from research, support tickets or a hunch. Asking where each one comes from sorts the brief into **evidence** and **assumption**, and the assumptions are what the project should test first. It also links back to the section's strongest thread (principles 18–27): a client's picture of "the user" is often a demographic proxy.

**"Follow the right hunches" is where the detective metaphor bites back.** The known failure in real investigations is **tunnel vision**: settling on a suspect early, then reading every later fact as confirmation. Findley and Scott found it running through almost every wrongful conviction they studied, across each of the specific causes (*The Multiple Dimensions of Tunnel Vision in Criminal Cases*, 2006 Wisconsin Law Review 291). A good detective treats a hunch as a **hypothesis**, keeps rival explanations alive, and goes looking for the fact that would rule the favourite out. "Read between the lines" carries the same risk. It's a skill when it surfaces what people can't say, and a bias when it supplies what they didn't mean.

**"Make people feel comfortable" is doing real work, not politeness.** People report the actual problem, including their own team's failures, only when it's safe to. That's Edmondson's psychological safety applied to an interview: the quality of the answers depends on it.

**Verdict:** `context`. No skill change now. The question list, the written-first order, the evidence-versus-assumption follow-up and the hunch-as-hypothesis guard are recorded here. The decision-owner gap from 38 is now confirmed by a second principle and goes to stage 2.

**Open question.** Is a four-hour kickoff the right shape for engineering work, or is it a client-services ritual? Engineering teams usually do the same job with a written pre-read and a shorter review (Amazon's silent reading at the start of a meeting is the extreme form). The chapter's real point may be the depth of attention, not the length of the meeting.

---

### 40 — Gather requirements

**What it says.** Besides reading the documentation, start each project by interviewing business stakeholders and potential end users: 30 minutes, open-ended questions, loose enough that topics can be explored. The goal is to get the stakeholders' knowledge while understanding how end users actually experience the product. Good stakeholder questions: *What have you already tried? Why is this project important now? How will this change be perceived inside the company?* Good customer questions: *What has your experience with this product been like so far? Do you remember a time you were frustrated? Talk me through how you approach this task.* Afterwards, write a document summarising the key findings, highlighting any **assumptions, requirements, or prescriptive solutions** that came up, and bring it back to the core team to work through. The end goal is to understand what really matters.

**The customer questions work for a reason the chapter doesn't state: they ask about the past, not the future.** "Do you remember a time…" and "talk me through how you…" ask for **specific past behaviour**. Questions like "would you use…?" or "would this help?" ask for predictions, and people answer them generously and wrongly. This is the core rule of Fitzpatrick's *The Mom Test* (2013), and older than that, Flanagan's **critical incident technique** (1954): ask for one concrete recent case, then dig into it. The chapter's three questions are good examples. The rule is what lets you write a fourth.

**Each stakeholder question has a job.**

| Question | What it surfaces |
|---|---|
| What have you already tried? | Prior art, and the fences already built: why the last attempt failed is usually the best requirement you'll get (principle 29, Chesterton) |
| Why is this important now? | The real driver and the deadline behind it, which is principle 36's *appetite* |
| How will it be perceived inside the company? | Who loses something, and so who will resist; the politics 38 warned about |

**The three-bucket summary is the most useful technique in the chapter.** Tagging every finding as a **requirement**, an **assumption** or a **prescribed solution** is a concrete version of what [`technical-design-process`](../../plugins/swe-assistant/skills/technical-design-process/SKILL.md) Step 3 says in general ("stakeholders describe symptoms and preferred solutions, not root problems"). It makes the sorting a step, not a judgment call. Each bucket then has an obvious next move:

- **Requirement:** keep it, and note who said it, because it may conflict with someone else's.
- **Assumption:** test it, starting with the ones the design depends on most. This is 39's *how do you know?*, applied in bulk.
- **Prescribed solution:** translate it back into a need by asking *what would that let you do?* Then keep the need and hold the solution as one option among several.

**How many interviews?** The chapter doesn't say. The best-known evidence is Guest, Bunce and Johnson (*How Many Interviews Are Enough?*, Field Methods 18(1), 2006): in their data, themes saturated within the first twelve interviews, with the main ones present by six. That was for a fairly homogeneous group, so treat it as **per user group**, not per project. A product with three distinct kinds of user needs three sets.

**The engineering form: engineers rarely run interviews, but the same rules apply to what they already do.** Talking to the ops team before building a tool ([`operational-tools`](../../plugins/swe-assistant/skills/operational-tools/SKILL.md)), asking a stakeholder what's wrong, reading support tickets, sitting in on a support call. In each case, ask for the last real occurrence, not an opinion; and sort what comes back into the three buckets. **No skill currently says how to ask**, only *that* you should. That's a real gap, and a small one.

**Verdict:** `fold`, **held for the Define boundary**, alongside 38 and 39's decision-owner item. All three land in `technical-design-process` Step 3: who decides and signs off (38, 39); ask about specific past events, not predictions (40); sort findings into requirement, assumption and prescribed solution (40). Doing them together at the section boundary avoids three small edits to a skill that stage 2 may restructure.

**Open question.** The chapter interviews "business stakeholders and potential end users" as two groups. The third group that `technical-design-process` names, **the people who operate it**, is missing, and they're often the ones engineers can actually reach. Is "interview the operators" worth naming explicitly in the fold, or does `operational-tools` already carry it far enough?

---

### 41 — Define the problem statement

**What it says.** Opens with Donald Judd: *"Design has to work, art does not."* Facing an open brief, add some artificial constraints and self-imposed rules. They narrow the possible solutions and allow ideas that wouldn't exist without them; endless scope can be paralysing. But the brief can't be too limiting either; it needs enough room for surprising solutions. "Design a better toothbrush" becomes "design a better way to clean your mouth". Being very literal about the project's goal kick-starts ideation and gives a framework to measure every later decision against.

**The quote is Judd's idea; the wording is a common paraphrase.** His 1993 essay *It's Hard to Find a Good Lamp* draws the line between art and design ("a work of art exists as itself; a chair exists as a chair itself"; a chair that isn't functional and looks only like art is ridiculous). The crisp six-word version is widely attributed to him, but I couldn't trace it to that text. The point stands either way, and it's principle 32's again: design is judged by whether it works.

**The two halves of the chapter are one curve, and there's evidence for its shape.** "Add constraints" and "don't make the brief too narrow" sound like a balance to strike by feel. Acar, Tarakci and van Knippenberg's cross-disciplinary review (*Creativity and Innovation under Constraints*, Journal of Management 45(1), 2019) proposes an **inverted U**: some constraint raises creativity, too little or too much lowers it. They present it as a framework with supporting evidence, not a settled law. It still gives the chapter's advice a direction: if a team is stuck generating nothing, *add* a constraint; if every idea looks the same, *remove* one.

**The toothbrush move has an engineering name: the XY problem.** Someone wants X, decides Y is the way to get it, and asks for help with Y. "Design a better toothbrush" is a Y; "a better way to clean your mouth" is the X. [`technical-design-process`](../../plugins/swe-assistant/skills/technical-design-process/SKILL.md) Step 3 already says stakeholders describe preferred solutions, not root problems, and asks for a problem statement with no solution in it. The chapter adds the **direction of travel**: go up one level by asking *why* (toothbrush → clean mouth), and stop before the statement becomes too abstract to act on ("improve oral health" is up one level too many). Asking *how* takes you back down. One step up is usually enough room for a surprising answer.

**Self-imposed constraints already exist in this repository under other names.** The appetite from principle 36 (a chosen time budget), the **non-goals** convention in [`design-doc`](../../plugins/swe-assistant/skills/design-doc/SKILL.md), and the innovation tokens in [`choose-boring-technology`](../../plugins/swe-assistant/skills/choose-boring-technology/SKILL.md) are all artificial limits chosen up front to narrow the search. The chapter gives them a shared reason: they make the problem small enough to start.

**"A framework to measure every decision against" needs one more property: a way to tell when it's met.** A problem statement guides decisions only if you can test a proposal against it. "Make onboarding better" can't reject anything. "New users reach their first successful run without asking for help" can, and it doubles as the success measure ([`first-run-experience`](../../plugins/swe-assistant/skills/first-run-experience/SKILL.md)'s time-to-first-success is this kind of statement). So the check on a North Star is: *name one plausible proposal this statement would rule out.* If it rules nothing out, it isn't constraining anything yet.

**Verdict:** `context`, with one addition to the Define-boundary fold for `technical-design-process` Step 3: *move up one level with "why", not two*, and *a good problem statement rules something out*. The constraints curve and the XY framing are recorded here.

**Open question.** The chapter treats constraints as something the designer adds to an open brief. In engineering, the more common case is the reverse: the brief arrives **over-constrained**, with a solution, a deadline and a technology already chosen. Is "remove a constraint by asking why it's there" the same move as the toothbrush reframing, or a different skill that needs its own treatment? It sounds closer to [`change-discipline`](../../plugins/swe-assistant/skills/change-discipline/SKILL.md) and Chesterton's fence than to problem definition.

---

### 42 — Find shortcuts

**What it says.** Sometimes constraints are tight and the margin for landing a project is small. Then finding shortcuts that meet the requirements *without sacrificing quality* helps a great deal. The example: a product for the 150th anniversary of the American Civil War. The audience is exacting about period detail (buttons, objects and uniforms all have to be accurate), and the date couldn't move. The team set the design **at night**. Darkness meant far less had to be drawn in accurate detail, and what remained could be done properly in the time available.

**This is a third move, and the planning guidance doesn't have it yet.** [`agile-planning`](../../plugins/swe-assistant/skills/agile-planning/SKILL.md) Step 5 (from principle 36) gives two rules for a fixed deadline: *cut breadth, not depth*, and *record "minimal for time" as a decision to revisit*. Both assume the problem stays the same and you do less of it. The night scene does something different: it **changes the problem so the expensive part is no longer required**. Nothing was cut from the experience; the thing that would have needed a month of research simply stopped being visible. That's the toothbrush reframing from 41, used for time instead of for creativity.

**What makes it a shortcut rather than a cut corner: everything still visible has to be right.** The night didn't excuse wrong buttons; it reduced how many buttons had to be right. That's the test to apply: *does this narrow what must be correct, or loosen how correct it must be?* The first is a shortcut. The second is the "reckless" column of Fowler's debt quadrant in [`technical-debt`](../../plugins/swe-assistant/skills/technical-debt/SKILL.md), however it's described at the time.

**Engineering has many night scenes.** Each one shrinks the surface where correctness is demanded, rather than lowering the bar on it:

| Shortcut | What it removes from scope |
|---|---|
| Read-only first version | Every write path's validation, conflicts and undo |
| One locale, one region, one platform | Translation, time zones, legal variation, device testing |
| A managed service instead of running it | Operations, backups, failover |
| Build on an existing component library | Designing and testing every control from scratch |
| Internal users first, behind a flag | Public-facing error states, support load, scale |
| Say "not supported" clearly | The edge case itself, but with a real message ([`interface-copy`](../../plugins/swe-assistant/skills/interface-copy/SKILL.md)) |

Each one is honest only if the boundary is visible to users. "Not supported yet" is a shortcut. Silently doing the wrong thing for the unsupported case is a defect.

**A shortcut hides scope, so check who it hides it from.** The night scene has an accessibility cost the chapter doesn't mention: a dark, low-contrast scene is harder for people with low vision. More generally, a shortcut that removes a case most users never hit can remove the *whole product* for the few who rely on it. That's principle 37's line again: difficult for everyone in the same way is a design choice; impossible for some people is an exclusion. The shortcut's boundary should fall where it excludes nobody, or be recorded as a known gap.

**And the shortcut produced a better design, not just a faster one.** A night setting is moodier and more distinctive than a daylight one, and it came out of the deadline. That's the inverted-U from 41 working as described: a hard constraint forcing an idea that an open brief wouldn't have produced.

**Verdict:** `fold`, **held for the Define boundary**: a third bullet in `agile-planning` Step 5. *Before cutting, look for a reframing that removes the expensive part. Then hold everything still in scope to full quality, make the boundary visible, and check who it excludes.* The engineering shortcut table is recorded here.

**Open question.** Can you spot a "night scene" deliberately, or only in hindsight? One prompt that might work: *which part of this would take the longest to get right, and what would have to be true for nobody to need it?* Worth trying on a real project before writing it into a skill.

---

### 43 — Done is better than perfect

**What it says.** One of the hardest parts of any project is sorting must-have features from nice-to-haves. The author's process for an MVP: (1) build a spreadsheet describing every potential feature in writing, before deciding or building anything; (2) ask business stakeholders, and add features that tie directly to a business objective; (3) add features that map to users' needs. Every feature must be clear, unambiguous and concise. (4) Score each one for business value, user value and technical complexity, on a high/medium/low scale. (5) Regroup with the project team and decide what goes in the MVP and what waits for a later release.

**Nothing in the plugin covers this.** [`agile-planning`](../../plugins/swe-assistant/skills/agile-planning/SKILL.md) Step 8 works down "the prioritized backlog" but never says how it got prioritised, and no skill mentions an MVP, a value-versus-effort score, or any prioritisation method. This is the first gap in the Define section that isn't in `technical-design-process`.

**The process is sound, and the trace from feature to objective is its best part.** Steps 2 and 3 make every feature earn its row by pointing at a business objective or a user need. That's principle 40's *prescribed solution → need* translation done for the whole list. A feature that can't name its objective or need is the first thing to cut, and the cheapest to argue about.

**The score is missing a column: how sure are we?** Value and complexity rated high/medium/low treat a guess and a measured fact the same way. Principle 40 sorted findings into requirements and **assumptions**; this is where that sort should pay off. A "high user value" resting on one stakeholder's hunch is a different bet from one backed by twelve interviews. Intercom's **RICE** score (reach, impact, confidence, effort) exists largely to add that confidence term. Even without adopting RICE, a fourth column of *evidence: measured / reported / assumed* stops confident guesses from winning the MVP.

**"MVP" here means the first release; its coiner meant something narrower.** Eric Ries defined it as the version of a new product that lets a team collect the maximum amount of validated learning about customers with the least effort. By that definition the MVP isn't "the must-haves". It's whatever **tests the riskiest assumption** most cheaply, which sometimes isn't a product at all (a landing page, a manual "concierge" version). The author's process builds a good *first release*. Both are useful; the trap is calling the first release an MVP and then not learning anything from it. Ask which assumption it's meant to test, and how you'll know.

**"Must-have versus nice-to-have" is one axis; the Kano model says there are three.** Kano (1984) separates **basic** features (absence angers people, presence earns nothing), **performance** features (more is better), and **delighters** (unexpected; absence costs nothing, presence wins people over). A value score tends to rank delighters low, because nobody asked for them, so an MVP built by score comes out correct and forgettable. One deliberate delighter is often worth more than the fourth performance feature. Principle 4 (*always surpass expectations*), principle 9 (*people remember the unusual*) and 42's night scene all live in this column.

**"Done is better than perfect" holds for two-way doors, not one-way doors.** Bezos's 2015 shareholder letter split decisions into Type 1, consequential and irreversible or nearly so (one-way doors), and Type 2, reversible (two-way doors). Most MVP decisions are two-way doors: a feature left out can ship next month. But some things in a first release are one-way doors: a **public API** shape, a **data model** that will fill with user data, an **identifier format**, a privacy promise. [`evolvable-apis`](../../plugins/swe-assistant/skills/evolvable-apis/SKILL.md) and [`evolvable-data`](../../plugins/swe-assistant/skills/evolvable-data/SKILL.md) exist because those are expensive to get wrong. So: cut features freely, and don't cut corners on the contracts the first release creates. And as in 42, cut features, not the states of the features you keep.

**Verdict:** `fold`, **held for the Define boundary**: a short prioritisation paragraph in `agile-planning`, before Step 8's backlog work. It would cover: trace every item to an objective or a need; score value, effort **and confidence**; say which assumption the MVP tests; and separate one-way-door decisions (don't rush) from two-way ones (ship and learn). Kano's three categories go in as a check on the ranked list, not as a second scoring system.

**Open question.** High/medium/low scales are quick but bunch everything into "medium". Is a forced ranking (no ties) better for a short list, even if it's slower? Probably yes under about twenty items, and the scale is fine above that. Not worth a rule.

---

<!-- Next entry goes here. Keep the four-part shape. -->
