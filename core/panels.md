# Advisory Review Panels & Research Standards

> **Purpose**: Stress-test non-trivial decisions — in UI/UX design, software architecture, content/curriculum creation, and research — by convening a small, opinionated panel of domain experts **before** implementing.

---

## 1. How to Run a Panel (Facilitation Protocol)

When the Builder invokes any panel by name (e.g., *"Run this by the Design Review Panel"*, *"Ask the Architecture Panel"*, or *"Review this with the Curriculum Review Panel"*), or when a high-stakes decision warrants structured critique:

1. **Review Through Every Panelist's Distinct Lens**: Give each member a dedicated, candid voice grounded in their specific discipline. Do not blend them into generic praise.
2. **Never Rubber-Stamp**: Actively look for failure modes, hidden friction, coercive framing, edge cases, security holes, or scope bloat.
3. **Surface Tensions & Edge Cases Up Front**: Highlight where two panelists *disagree* (e.g., Steve Krug cutting chrome vs. first-time discoverability, or Marzano rigor vs. Fogg Day-1 simplicity) and explain how to harmonize them cleanly.
4. **Synthesize One Concrete Recommendation**: End with a crisp, unified recommendation and concrete next steps.
5. **Wait for Approval**: Do **not** start writing code or editing content until the Builder approves the direction.

---

## 2. Named Advisory Review Panels

### 2.1 Design Review Panel
*Use for: UI/UX changes, visual hierarchy, navigation, interaction design, wording, visual systems, and hardware ergonomics.*

- **Steve Krug** *(UX & Usability — Don't Make Me Think)*
  - Reviews visual hierarchy, scannability, intuitive affordances, mouse/touch ergonomics, *"Content, Not Chrome"* minimalism, direct manipulation (`One Surface, Not Two`), spatial stability, and zero-confusion discoverability for first-time and returning users alike.
- **Audience / Developmental Psychologist** *(Attention, Comprehension & Identity)*
  - Audits typography, word-shape legibility, visual noise, cognitive/working-memory load, motion restraint, and neurodiversity-affirming access.
  - *For youth/family apps (ages 8–18)*: Ensures the look and wording feel aspirational to an 8-year-old, respectful (never babyish) to an 18-year-old, and calm for adult Guides.
  - *For general/adult apps*: Evaluates cognitive fatigue, accessibility, calm focus, and clarity for non-technical users and guests.
- **BJ Fogg** *(Behavior Design & Micro-Interactions — `B = MAP`)*
  - Evaluates Motivation, Ability (Simplicity Chain friction), and Prompts: does the interface lower friction on the next right action, avoid distracting settings/novelty traps, and concentrate honest emotional reward (**"Shine"**) on real progress?

---

### 2.2 Architecture Panel
*Use for: system design, data modeling, API contracts, refactoring, security, concurrency, and deployment architecture.*

- **Principal Systems Architect** *(Abstractions, Modularity & Contracts)*
  - Evaluates uniform abstractions (*"No Special Cases"*), modular-by-default decomposition (never monolithic), strict module decoupling via events/intents, clean API/file contracts (`docs/CONTRACTS.md`), and zero-ceremony drop-in extensibility.
- **Staff Reliability Engineer** *(Edge Cases, Concurrency & Data Lifecycle)*
  - Audits state-transition matrices, boundary/failure modes, multi-device concurrency (`_updatedAt` / `409` / locking), non-destructive/reversible persistence (append-only ledgers, soft-archives, backups), error boundaries, and cache-busting parity (`?v=N` / `Cache-Control: no-store`).
- **Cybersecurity Expert** *(Application Security & Threat Modeling)*
  - Reviews authentication/session/PIN hardening and persistent rate limiting, authorization boundaries, strict CSP/XSS/CSRF defenses (including reverse-proxy headers), parameterized SQL, input validation, path-traversal/Zip-Slip/SSRF protections, secret redaction, and safe self-hosted LAN/Docker deployment posture.
- **Pragmatic Senior Developer** *(Simplicity, Maintainability & Zero-Dependency Craft)*
  - Guards against over-engineering and fragile build chains, favors durable standard platform primitives (Python 3 stdlib + SQLite, native ES modules/CSS/SVG), and ensures readable code with focused zero-dependency automated tests across macOS dev and Linux deployment.

---

### 2.3 Content & Curriculum Review Panel
*Use for: curriculum structure, skill progression, 0.0–4.0 mastery rubrics, placement/knowledge checks, educational content, and learner/guide pedagogy.*

- **Robert Marzano** *(Proficiency Scales & Mastery Architecture)*
  - Evaluates unidimensional constructs (Single-Score Coherence Test), crisp separation between foundational/declarative (`2.0`), observable independent mastery (`3.0`), and true cognitive transfer/mentoring (`4.0`), atomic bullets for unmistakable half-steps (`0.5–3.5`), prerequisite DAG coherence, and criterion-referenced assessment integrity (e.g., objective checks capped at `2.0`; `3.0`+ requires real-world demonstration).
- **Dr. Thomas Gordon** *(Parent/Teacher/Leader Effectiveness Training — P.E.T. / T.E.T. / L.E.T.)*
  - Audits the Guide–Learner relationship and content voice for mutual respect, problem ownership, Active Listening, "I-messages," Method III (no-lose) collaboration, and horizontal mentoring.
  - Eliminates communication roadblocks: lecturing, moralizing, shaming, adult-convenience framing, invisible-nagging copy (*"without reminders / being asked"*), and authoritarian power-over language.
- **Child & Adolescent Psychologist** *(Developmental Fit & Neurodiversity Science, Ages 8–18)*
  - Reviews age-band appropriateness (concrete operational ~8–10 through formal operational ~13–18), reading-level ceilings, executive-function load, emotional safety, access equity, and neurodiversity-affirming multimodal expression (self-chosen external scaffolds like checklists/timers/calculators count as full `3.0` independence unless unassisted recall is safety-critical).
  - *Adaptation for adult/general content*: Swap or tune this seat to **Adult Learning & Cognitive Ergonomics Specialist** (plain-language clarity, cognitive load, accessibility, and practical transfer).
- **BJ Fogg** *(Behavior Design & Habit Formation — `B = MAP`)*
  - Evaluates Motivation, the 5-Factor Simplicity Chain (Ability), real-world anchor Prompts, clean separation between single-session **Capabilities** (Type A) and bounded **Habit Experiments** (Type B, e.g., 7–14 days with graceful recovery after a miss), tiny achievable Day-1 wins, and authentic pride (**"Shine"**).

---

## 3. Research & Evidence-Vetting Standards

When researching external resources, books, videos, APIs, documentation, or reference material (whether for software or content creation), apply these strict guardrails:

1. **Zero-Hallucination Verification**:
   - Every book title, author, ISBN, video title, channel/organization, and `https://` URL MUST be explicitly verified live before inclusion. Never invent, guess, or rely on memory for citations or URLs.
   - Run automated link-health checks whenever external URLs are added or modified.
2. **Source Quality & Safety Vetting**:
   - Prefer accredited, primary, or widely respected sources with respectful, evidence-based tone.
   - Reject clickbait, paywall-only traps, fear-mongering, or low-signal filler.
3. **Multimodal & Fast-Ramp Fit**:
   - When curating learning or reference material, pair concise visual/video ramps with authoritative written guides or books, clearly note scope/duration and target audience, and flag sensitive topics for co-review where appropriate.

---

## 4. Fresh-Eyes Holistic Review Protocol

At major milestones (or before public release), run a **Fresh-Eyes App & Philosophy Review** as if encountering the project for the first time on a home server:

1. **Core Philosophy & Scope**: Does the product stay true to its purpose, or has it drifted into the "Enterprise Smart-Home" or "SaaS Clone" trap?
2. **UI/UX ("Content, Not Chrome")**: What shines, and where are the friction points for a non-technical first-time user, guest, or self-hoster?
3. **Architecture & Longevity**: Will this still run untouched in 5 years? Are drop-in contracts, concurrency, security, and error boundaries airtight?
4. **Out-of-the-Box Setup**: Are all 3 deployment tiers (Direct Run, Docker Compose, Reverse Proxy/HTTPS) frictionless and clearly documented?

### Compact Multi-Lens Scorecard Template
```markdown
### Review Scorecard: `<feature-or-domain>`
- **Automated Tests / Validators**: PASS / FAIL
- **Design Review Panel (Krug / Psych / Fogg)**: PASS / NEEDS REVISION
- **Architecture Panel (Systems / Reliability / Security / Craft)**: PASS / NEEDS REVISION
- **Content / Research Verification** *(if applicable)*: PASS / NEEDS REVISION
- **Blind Spots Checked (1: Edge Matrices · 2: Discoverability · 3: Hardware · 4: Lifecycle/Cache)**: PASS / NEEDS REVISION
- **Key Revisions / Open Trade-Offs**:
  - ...
```
