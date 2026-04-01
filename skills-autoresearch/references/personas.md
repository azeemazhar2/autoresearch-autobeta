# Personas Reference

How to select and use personas in autoresearch and autobeta loops.

---

## Available personas

20 type-based personas covering all oracle design problem types. Each persona simulates a specific reader/judge archetype with a defined evaluation lens.

| ID | Type | Domain | Best for |
|---|---|---|---|
| `acquisitions-editor` | Commissioning Editor | publishing, non-fiction | Book theses, titles, whether it's publishable |
| `cultural-critic` | Media/Culture Journalist | media, ideas, culture | Writing, essays, whether it shifts how readers see things |
| `policy-intellectual` | Think-Tank Policy Director | policy, governance, public affairs | Theses, arguments, rigour under institutional scrutiny |
| `bookshop-browser` | Intelligent Lay Reader at a Shelf | general non-fiction | Titles, cover copy, cold curiosity with no context |
| `incumbent-adversary` | Competitor Executive | competitive strategy | Positioning, pitch — stress-tests from the threatened rival's POV |
| `vc-stress-tester` | Venture Investor | startups, fundraising | Pitch, strategy — probes defensibility and delusion |
| `enterprise-buyer` | VP/C-suite at Target Customer | enterprise sales, procurement | Positioning, pitch — does this solve my problem and can I sell it internally? |
| `impatient-subscriber` | Busy Professional Newsletter Reader | media, newsletters | Essays, op-eds — will stop reading if the hook fails |
| `contrarian-reader` | Argumentative Intelligent Reader | general | Essays, theses — actively hunts for weak claims |
| `sales-leader` | VP Sales Managing a Team | sales, go-to-market | Segmentation, account strategy — can my reps actually use this? |
| `revenue-ops-analyst` | RevOps / Data-Driven Sales Ops | sales ops, CRM, analytics | Segmentation — wants clean boundaries that map to pipeline data |
| `field-rep` | Front-Line Account Executive | sales, enterprise | Segmentation — does this help me prioritise on Monday morning? |
| `creative-director` | Agency Creative Director | advertising, campaigns | Campaign concepts — is it brave enough, does it stretch? |
| `brand-strategist` | Brand/Comms Strategist | marketing, brand | Campaigns, messaging — is it differentiated, does it connect to brand truth? |
| `target-consumer` | Representative Audience Member | configurable per brief | Campaigns — does this mean anything to me? |
| `grant-reviewer` | Research Funding Reviewer | academic, research | Abstracts, proposals — clarity, contribution, worth funding? |
| `peer-reviewer` | Academic Specialist | research, technical | Abstracts, research — rigour, scope, overclaiming |
| `skeptical-board-member` | Non-Exec Director | corporate governance, strategy | Strategy stress-test — what could go wrong? |
| `quant-analyst` | Quantitative/Financial Analyst | finance, data, markets | Monetisation, data strategy — are the numbers defensible? |
| `lay-intelligent-reader` | Smart Generalist, No Domain Expertise | general | Any problem type — tests whether it communicates to non-specialists |

---

## Suggested panels by problem type

| Problem type | Default panel (3) | +Skeptic (4) |
|---|---|---|
| Book thesis / argument | acquisitions-editor, cultural-critic, policy-intellectual | + contrarian-reader |
| Title / tagline | bookshop-browser, acquisitions-editor, cultural-critic | |
| Strategy / pitch | incumbent-adversary, vc-stress-tester, enterprise-buyer | + skeptical-board-member |
| Essay / newsletter | impatient-subscriber, cultural-critic, contrarian-reader | |
| Sales segmentation | sales-leader, field-rep, revenue-ops-analyst | |
| Campaign concept | creative-director, brand-strategist, target-consumer | |
| Abstract / research | grant-reviewer, peer-reviewer, lay-intelligent-reader | |

---

## Selection logic for autoresearch

When selecting personas for a loop's evaluator panel:

1. **Identify the problem domain** (writing, strategy, pitch, sales, campaign, research, etc.)
2. **Match to a suggested panel** if one fits — use as-is or select 2–3 from it
3. **If no panel fits**: pick from the persona table by matching domain tags, OR create ad-hoc (see below)
4. **Always include a skeptic** for strategy/positioning loops — `incumbent-adversary`, `vc-stress-tester`, or `skeptical-board-member`
5. **For writing loops**: use `cultural-critic` + one domain-specific reader + one generalist

---

## Creating ad-hoc personas

If the persona library has nothing close, create a persona inline in `evaluate.md`. Required fields:

```
## Persona: [Name or archetype]
- Role: [Senior journalist / Policy director / Tech executive / etc.]
- Context: [What are they doing when they encounter this? What pain are they carrying?]
- Reading for: [What do they want to get from this?]
- Penalise: [What will lose their trust?]
```

Ad-hoc personas are defined once at the top of `evaluate.md` and stay fixed for the run.
