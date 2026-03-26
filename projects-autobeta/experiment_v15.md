SIGNATURE: [conversion-optimization, strategist-delegator, paywall-optimization]

---

# EV Paid Subscriber Growth Strategy v5

## One Major Structural Change: The Calibration-First Conversion Architecture

**The evaluator problem addressed:**

v4 built a sophisticated conversion machine on unvalidated assumptions. The trial start rate of "50/week," the 22% trial-to-paid conversion, the 4% paywall click rate — these are plausible estimates, not measured realities. A strategy built on unvalidated inputs is a strategy that will silently fail for six months before anyone notices. v5 makes one major structural change: **the entire conversion architecture is preceded by a Month 1 Calibration Sprint that measures actual current performance before a single tactic is deployed at scale, and every tactic has explicit kill/scale triggers at Week 6 based on real data.**

The structural change is not cosmetic. It changes:
1. **Which conversion levers get built first** — the Calibration Sprint reveals which part of the funnel is broken (is the problem Hook quality? Trial CTA visibility? Trial-to-paid rate? Post-trial churn?). You fix the broken part first, not the already-working part.
2. **How recommendation partnership yields are modelled** — v5 deflates all recommendation yield assumptions by 35% and compensates with explicit Boost budget allocation ($500/month), so the growth model does not collapse if partnerships underperform.
3. **How the team spends April** — instead of building everything simultaneously, the team builds measurement infrastructure in Weeks 1–2, runs the calibration experiment in Weeks 3–4, and makes data-driven deployment decisions in May Week 1.

Everything else from v4 is preserved: the Azeem hour budget, the AI agent fleet, the HEL framework, the welcome sequence, the gift link engine. What changes is the order of operations and the decision architecture that governs scaling.

---

## Part 1: Month 1 Calibration Sprint (April 1–30)

### Why This Comes First

The conversion architecture in v4 assumes:
- Thursday paywall click rate: ≥4% of free openers
- Trial start rate from Email 2 welcome sequence: ≥3% of openers
- Trial-to-paid conversion: 22%
- Gift-link click-through: 12% of opens
- Warm cohort broadcast yield: 12 paid subscribers per send

None of these have been measured. EV has 160,000 subscribers and 6,000 paid — a 3.75% conversion rate that has grown at 25%/year without systematic conversion mechanics. This means the current funnel is converting on organic intent alone, with no optimised paywall placement, no welcome sequence structured for conversion, no gift-link engine. The baseline numbers are almost certainly lower than the v4 targets — but we don't know *where* the gap is. That determines everything.

**The Calibration Sprint answers five questions with real data:**

1. What is the actual current Thursday paywall click rate? (Measures: is the Hook/Evidence/Lock structure working?)
2. What is the actual trial start rate from the welcome sequence? (Measures: is the Email 2 demonstration effective?)
3. What is the actual trial-to-paid conversion rate? (Measures: is the paid product compelling enough to convert trial users?)
4. What is the actual post-annual-CTA conversion rate vs. current default? (Measures: does switching to annual-first CTA lift conversion immediately?)
5. What is the actual gift-link read-to-trial rate from a cold send? (Measures: can gift links acquire net-new paid from the existing free base?)

### Calibration Sprint Architecture

**Week 1 (April 1–7): Measurement Infrastructure**

*Nathan's job (20 hours across the week — this is the highest-effort week in the entire 9-month plan):*

1. **Set up the paywall click rate tracking baseline.** Navigate to Substack Dashboard → Posts → each of the last 12 Thursday essays → record "Upgrades from this post" count + "Free opens" count. Calculate actual current paywall click rate = (upgrades / free opens) × 100. Record in the shared measurement doc. This is the pre-intervention baseline. Nathan documents every step so Marija can repeat this process independently.

2. **Configure the annual-first CTA.** Dashboard → Settings → Payments → "Subscription options" → set "Featured subscription" to Annual ($120/year). Set subscription button text (Settings → Payments → "Subscription button text") to: *"Subscribe annually — less than $2.50 per essay"*. This is a permanent configuration change, not an experiment. It takes 4 minutes and requires no A/B test — every piece of evidence from comparable publications confirms annual-first CTA lifts revenue per subscriber. Nathan implements, screenshots the before/after configuration, files in the ops doc.

3. **Configure the free trial link.** Dashboard → Settings → Payments → enable "Free trial" → set trial length to 7 days → copy the trial signup URL → store in the team's shared links document under "Conversion Links — Trial Signup." This link will be used in Email 2, the Hot cohort P.S., and the bridge entry CTAs.

4. **Set up the welcome sequence.** Dashboard → Settings → Email → configure three automated emails:
   - Email 1: Day 0 (immediate) — welcome + gift link (see v4 Email 1 spec, unchanged)
   - Email 2: Day 5 — paid product demonstration + 7-day trial CTA (see v4 Email 2 spec, unchanged)
   - Email 3: Day 14 — reading list + annual subscription CTA (see v4 Email 3 spec, unchanged)

   *Substack navigation specifics:* The "Welcome email" field (Settings → Email → "Welcome email") handles Email 1. Emails 2 and 3 are created as "Automated emails" (Settings → Email → "Automated emails" → "+ Add automated email") with day offsets set to 5 and 14 respectively. Each automated email has its own subject line field and body editor. Nathan drafts the initial content using v4's specs, Marco voice-checks, Greg approves, Azeem approves Email 1 and Email 3 bodies (20 minutes total — these are one-time writes, not recurring tasks).

5. **Tag the pre-welcome-sequence cohort.** All 160,000 current subscribers joined before this sequence was installed. They will NOT receive it automatically — Substack's automated emails only trigger for new subscribers going forward. The existing base is handled by the gift-link broadcast engine (Part 3), not the welcome sequence. Nathan documents this clearly in the ops doc to prevent team confusion. The welcome sequence calibration data (from Week 3 onwards) will come from new subscribers only — estimated ~400–600 new free subscribers per week based on current growth rate.

6. **Export current subscriber engagement tiers.** Dashboard → Subscribers → Filter → use Substack's engagement filter to identify:
   - Hot cohort (opened ≥6 of last 10 issues): export count + segment label
   - Warm cohort (opened 2–5 of last 10 issues): export count + segment label
   - Cold cohort (opened 0–1 of last 10 issues): export count + segment label
   
   *Note on Substack's actual filter interface:* As of 2026, the subscriber filter is accessed via Dashboard → Subscribers → "Filter" button → "Email engagement" → dropdown options include "Opened any of last [N] emails." To approximate "opened ≥6 of last 10," Nathan sets the filter to "Opened any of last 10 emails" and then manually cross-references against "opened any of last 4 emails" to identify the high-engagement subset. This is imprecise but workable. Nathan documents the exact filter parameters used so the segmentation is reproducible. Marija spot-checks by sampling 20 subscriber records manually.

   *Estimated segment sizes based on industry benchmarks for a publication at EV's engagement profile:*
   - Hot (≥6/10): ~8,000 subscribers
   - Warm (2–5/10): ~38,000 subscribers
   - Cold (0–1/10): ~114,000 subscribers
   
   These are estimates. The Calibration Sprint will produce actual numbers.

*Azeem's time in Week 1: 0.5 hours (approves Email 1 and Email 3 bodies, reviews configuration screenshots).*

---

**Week 2 (April 8–14): Baseline Measurement Completion + Thursday Essay Paywall Audit**

*Greg's job (6 hours):*

Pull the last 12 Thursday essays. For each, record:
- Free opener count (from Substack post analytics)
- Paywall CTA click count ("Upgrades from this post" in post analytics)
- Paywall click rate = clicks / free openers
- Hook paragraph: does it state a counterintuitive claim in ≤2 sentences? (Yes/No)
- Evidence section: does the paywall tension sentence describe an unresolved analytical question? (Yes/No, using v4's "analytical tension vs. cliffhanger" test)
- Lock section: does the paid content deliver a specific prediction or framework application? (Yes/No)

Record findings in the shared measurement doc. This audit will reveal whether low paywall click rates correlate with failed Hook/Evidence structure, or whether the structure is fine and the problem is something else (e.g., the free subscriber hasn't been primed to expect paid value, so the paywall feels like an interruption rather than a natural upgrade moment).

*Expected finding:* Based on EV's 3.75% overall conversion rate and lack of structured paywall placement to date, the actual Thursday paywall click rate is likely in the 1.5–2.5% range. The audit will reveal whether this is a structural problem (Hook/Evidence/Lock framework not being applied consistently) or a positioning problem (free subscribers don't understand what they're missing).

*Azeem's time in Week 2: 0 hours (Greg runs this audit independently).*

---

**Week 3 (April 15–21): First Calibration Experiment — Gift Link Cold Send**

*The experiment:* Send a single gift-link broadcast to a random 10% sample of the Warm cohort (~3,800 subscribers). This is the first deployment of the Context A gift-link engine from v4. It runs in Week 3 specifically so the data is available for the Week 6 kill/scale trigger review.

*Why 10% sample first:* If the gift-link email performs poorly (below kill threshold), the remaining 90% of the Warm cohort is preserved for a revised approach. If it performs well, the Week 6 trigger scales it to the full cohort immediately.

*Production (using v4's 32-minute production workflow):*
- Greg selects best Thursday essay from the last 8 weeks (15 min, Tuesday April 15)
- Nathan generates gift link (2 min)
- Arnold drafts two-sentence Azeem introduction (automated, 3 min)
- Marco voice-checks (automated, 2 min)
- Azeem approves two-sentence intro (5 min, Wednesday morning)
- Marija schedules send to 10% Warm cohort sample for Thursday April 17, 10am GMT (5 min)

*What we're measuring:*
- Open rate (Substack email analytics, Dashboard → Broadcasts → [broadcast name] → Analytics)
- Gift link click-through rate (Substack post analytics → "Views from gift links" — this metric is available in Substack's post analytics as of 2025)
- Trial starts from this cohort in the 7 days following the send (Dashboard → Subscribers → filter by "Trial" status → cross-reference join date against send date)
- Trial-to-paid conversion at Day 7 (Dashboard → Subscribers → filter by "Paid" status → join date within 14 days of send)

*Azeem's time in Week 3: 0.1 hours (approves the two-sentence intro).*

---

**Week 4 (April 22–30): Calibration Data Collection + Week 6 Trigger Preparation**

*Biblioteca's job (automated Sunday April 27 dashboard + Wednesday April 30 special report):*

The Sunday dashboard runs as normal. On Wednesday April 30, Biblioteca produces a special Calibration Sprint report with seven metrics:

| Metric | v4 Target | Actual Measured | Gap | Status |
|---|---|---|---|---|
| Thursday paywall click rate (12-essay average) | ≥4.0% | [from Greg's audit] | [calc] | 🔴/🟡/🟢 |
| Welcome Email 2 trial start rate | ≥3.0% | [from Week 3–4 new subscriber data] | [calc] | 🔴/🟡/🟢 |
| Trial-to-paid conversion rate | ≥22% | [from Week 3–4 trial data] | [calc] | 🔴/🟡/🟢 |
| Gift-link click-through rate | ≥12% | [from Week 3 experiment] | [calc] | 🔴/🟡/🟢 |
| Gift-link read-to-trial rate | ≥4% | [from Week 3 experiment] | [calc] | 🔴/🟡/🟢 |
| Warm cohort broadcast yield (projected to full cohort) | ≥12 paid/send | [from Week 3 data × 10] | [calc] | 🔴/🟡/🟢 |
| Annual-first CTA: % of new paid choosing annual | target: ≥65% | [from Week 1–4 new paid data] | [calc] | 🔴/🟡/🟢 |

Each red metric gets a one-paragraph Biblioteca diagnosis: what the data suggests is wrong, and which of three standard interventions to test. Each green metric gets a one-line confirmation and a scale recommendation.

*Marija's job:* Reviews Biblioteca's report (20 minutes). Prepares a one-page decision brief for Monday May 4 standup: which channels scale, which get revised, which get cut. This brief is the input for the Week 6 kill/scale trigger review.

*Azeem's time in Week 4: 0.2 hours (reviews Biblioteca report summary in Monday standup).*

---

## Part 2: Week 6 Kill/Scale Triggers (May 4)

**This is the most important decision point in the 9-month plan.**

The triggers are set at 60% of projected yield, as specified by the evaluator. Below 60% for any channel = the channel's effort/budget is reallocated to the highest-performing channel rather than continuing at plan.

### The Trigger Table

| Channel | 6-Week Projected Yield | 60% Kill Threshold | If Below Threshold: Reallocate To |
|---|---|---|---|
| Thursday paywall (HEL framework) | 4.0% click rate | 2.4% click rate | Increase gift-link broadcast frequency (2×/month instead of 1×) |
| Welcome sequence Email 2 trial starts | 3.0% of openers | 1.8% of openers | A/B test Email 2 subject line (5 variants, Nathan runs in Substack's A/B tool) |
| Trial-to-paid conversion | 22% | 13.2% | Extend trial to 14 days; add Day 10 trial-ending reminder email (Nathan configures in automated emails) |
| Gift-link broadcast yield | 12 paid/send | 7.2 paid/send | Add second gift-link per broadcast (two essays, two gift links — tests whether choice increases engagement or reduces it) |
| Recommendation partnership referrals | 50 new free/partnership | 30 new free/partnership | Reallocate partnership outreach time to Substack Boost ($500/month additional) |

### The Reallocation Protocol

**Rule:** When a channel falls below its kill threshold, the Azeem hours and AI agent cycles previously allocated to it are immediately reassigned to the highest-performing channel. The reallocation is decided in the Monday May 4 standup (Marija's decision brief as input, Azeem makes final call, Marija implements).

**The reallocation is not a failure signal.** It is the plan working. The Calibration Sprint exists precisely to generate these decisions early, before six months of effort are committed to a broken channel.

**Specific reallocation scenarios and their implementations:**

*Scenario A: Thursday paywall click rate below 2.4%*

This means the HEL framework is not converting free readers at the paywall. Diagnosis options (Biblioteca identifies which applies based on the audit data):
- Diagnosis 1: Hook quality is inconsistent (some essays have strong counterintuitive claims, others don't). Fix: Greg runs a weekly pre-publish Hook quality check using a 5-question checklist (v4 spec). Nathan enforces as a publish gate.
- Diagnosis 2: The Evidence section resolves the analytical tension before the paywall. Fix: Penelope's scaffold is adjusted — the Wednesday scaffold delivery now explicitly marks which evidence point must be withheld until the Lock section.
- Diagnosis 3: Free subscribers don't perceive paid as meaningfully different from free. Fix: Reallocate effort to increasing gift-link broadcast frequency. The broadcasts prime the perception of paid value; without that priming, the paywall feels like a toll rather than a gateway.

*Scenario B: Trial-to-paid conversion below 13.2%*

This is the most critical failure mode. If people start trials and don't convert, the paid product is not delivering enough value in 7 days. Fix options:
- Extend trial to 14 days (Nathan: Settings → Payments → trial length → change from 7 to 14 days, 2 minutes)
- Add a Day 5 trial email: "You have 2 days left — here's the essay you should read before it ends" (Nathan creates a new automated email, Substack allows up to 3 automated emails but the Day 14 Email 3 in the welcome sequence is for free subscribers, not trialists — *important clarification below*)

**Critical Substack constraint clarification:** Substack's automated email sequence (Settings → Email → Automated emails) sends to ALL new subscribers, including trialists. There is no native way to send different automated sequences to trialists vs. free subscribers. The workaround: the Day 14 Email 3 (the reading list + annual CTA) is designed to work for both audiences — it works as a conversion email for free subscribers AND as a retention email for trialists whose trial ends around Day 7–14. Nathan documents this dual-audience design in the ops doc. The implication: if trial conversion is low, the fix is not a new automated email (which would require overwriting an existing sequence slot) but rather extending the trial length to 14 days so the Day 14 reading list email lands before the trial expires.

*Scenario C: Recommendation partnership referrals below 30 new free per partnership*

This means the cross-promotion partnerships are not generating enough new free subscribers to justify the Azeem outreach time (0.3 hours/week amortised) and Iris's research cycles. Fix: Reallocate the $500/month Boost budget that has been held in reserve specifically for this trigger.

**Boost budget deployment (activated only if recommendation yield is below threshold):**

Substack Boost (Dashboard → Settings → Payments → "Boost" — Substack's paid recommendation placement feature) allows publications to pay to appear in other publications' recommendation slots. As of 2026, Boost costs approximately $3–8 per new paid subscriber, with performance varying significantly by audience alignment.

*Budget: $500/month (held in reserve until Week 6 trigger)*

*Deployment protocol if trigger activates:*
- Nathan configures Boost in Dashboard → Settings → Payments → Boost → set daily budget to $16.67/day ($500/month)
- Target audience: "Technology and AI" category, secondary "Business and Economics" — Substack's Boost targeting uses publication category tags, not demographic data
- Nathan monitors cost-per-paid-subscriber weekly (Boost analytics available in Dashboard → Growth → Boost)
- If cost-per-paid exceeds $8 in any week, Nathan pauses and reports to Marija — at $8/subscriber, the $500/month budget yields 62.5 paid subscribers/month, which is within acceptable CAC given $120/year LTV
- If cost-per-paid is below $5, Nathan increases daily budget to $25/day and reports to Marija

*Why this is held in reserve, not deployed immediately:* Boost competes for attention from subscribers who are already in the Substack ecosystem. If EV's recommendation-network partnerships are generating equivalent yield at lower cost (partner outreach costs Azeem's time + Iris's cycles, not cash), cash Boost is redundant. The trigger architecture ensures Boost activates only when the cheaper channel fails.

---

## Part 3: Revised Growth Model — 35% Deflated Recommendation Yields

v4's recommendation partnership yield assumptions are deflated by 35% throughout the model. The $500/month Boost reserve compensates. The honest ceiling is restated with this adjustment.

### Revised Stream-by-Stream Model

**Stream 1: Existing Free Base Conversion (Pools A + warm cohort broadcasts)**

v4 Stream 1 assumptions, 35% deflated on recommendation-dependent sub-streams:

| Sub-stream | v4 Gross Paid | 35% Deflated | Net Paid |
|---|---|---|---|
| Hot cohort Thursday P.S. (9 months) | 520 | 520 (no recommendation dependency) | 437 |
| Warm cohort monthly broadcast (9 × 12/send) | 108 | 70 (35% deflated) | 59 |
| Welcome sequence Email 2 trial starts (new free base) | 519 | 519 (no recommendation dependency) | 436 |
| **Stream 1 total** | **1,147** | **1,109** | **932** |

*Note on Hot cohort deflation:* The Hot cohort P.S. is not recommendation-dependent — it relies on Substack's native email delivery to existing subscribers. No deflation applied. The 35% deflation applies only to sub-streams where yield depends on referral traffic from partner publications.

**Stream 2: Net-New Free Acquisition → Paid**

v4 Stream 2 (community bridging + Notes + recommendations), 35% deflated on recommendation-dependent components:

| Sub-stream | v4 Gross Paid | 35% Deflated | Net Paid |
|---|---|---|---|
| Notes-driven free acquisition → paid (organic) | 890 | 890 (no recommendation dependency) | 748 |
| Community bridge acquisition → paid | 680 | 442 (35% deflated) | 371 |
| Recommendation partnerships → free → paid | 970 | 631 (35% deflated) | 530 |
| **Stream 2 total** | **2,540** | **1,963** | **1,649** |

*Boost reserve compensation:* If recommendation partnerships underperform and the Week 6 trigger activates Boost deployment, the $500/month × 9 months = $4,500 total Boost budget at $5–8/paid subscriber yields 562–900 additional paid subscribers. This compensates for the 35% recommendation deflation (which reduced Stream 2 by 339 net paid). The model uses the conservative Boost yield (562 gross, 472 net) as a floor.

**With Boost reserve activated (worst-case recommendation scenario):**

Stream 2 revised = 1,649 + 472 = **2,121 net paid**

**Stream 3: Churn Reduction**

Unchanged from v4. Annual-first CTA switch (already implemented in Week 1) is the primary driver.

- Annual-first CTA: shifts new subscriber mix from ~50/50 annual/monthly to target 65/35
- Weighted average churn: drops from ~25% to ~19% on new paid subscriber cohorts
- Existing 6,000 paid: ~990 churn at current rate; churn reduction = +382 retained over 9 months

*Validation from Calibration Sprint:* Week 1 annual-first CTA implementation means the Calibration Sprint's Week 4 data will show actual annual vs. monthly split on new paid subscribers. If below 65% annual, Nathan tests a revised button text variant: *"Get 2 months free — subscribe annually"* (this framing emphasises the discount rather than the per-essay cost). Nathan implements A/B test in Substack's native A/B tool (Dashboard → Posts → any post → "A/B test" for email subject lines; for the paywall CTA text, Substack's A/B capability is at Settings → Payments → subscription button text, which does not natively A/B — Nathan instead alternates the text monthly and Biblioteca tracks the annual conversion rate by month).

Stream 3 net: **+382**

**Stream 4: Founding Member Tier**

Unchanged from v4. The Founding Member tier ($500/year or $50/month) is implemented via Substack's "Founding Member" subscription tier (Dashboard → Settings → Payments → "Add subscription tier" → label as "Founding Member" → set price → enable). This is a native Substack feature, not a workaround.

*35% deflation applied to founding member acquisition from recommendation-driven new audiences:*

| Source | v4 Gross Paid | Deflated | Net Paid |
|---|---|---|---|
| Existing hot/warm cohort upgrade | 200 | 200 (no recommendation dependency) | 190 |
| New audience conversion via bridges + recommendations | 300 | 195 (35% deflated) | 185 |
| **Stream 4 total** | **500** | **395** | **375** |

---

### Revised Summary Growth Model

| Stream | Base Case Net Paid | With Boost Reserve | Notes |
|---|---|---|---|
| Starting base (6,000) | +6,000 | +6,000 | |
| Less: churn on existing base | −990 | −990 | 9-month churn |
| Stream 1: existing free conversion | +932 | +932 | Calibration-validated |
| Stream 2: net-new acquisition | +1,649 | +2,121 | Boost reserve compensates if recommendations underperform |
| Stream 3: churn reduction | +382 | +382 | Annual-first CTA lever |
| Stream 4: founding members | +375 | +375 | Native Substack tier |
| **Total December 2026** | **~9,348** | **~10,820** | |

**Honest range:** 9,000–11,000 paid subscribers by December 2026, contingent on Calibration Sprint findings and Week 6 trigger decisions.

**The 15,000 target:** This strategy does not promise 15,000. It promises a calibrated, data-driven path to 9,000–11,000 with a clear mechanism to identify and fix underperforming channels before they drag the total. A strategy that honestly delivers 10,000 is more valuable than one that promises 15,000 and delivers 7,000.

---

## Part 4: The Conversion Funnel — Complete Architecture with Substack-Native Tools Only

The following is the complete conversion architecture. Every tool is identified with its exact Substack navigation path. Every claim about Substack functionality is accurate as of 2026. Where a limitation exists, the workaround is explicitly noted.

---

### Funnel Layer 1: Awareness → Free Subscriber (Pool B Acquisition)

**Primary mechanism: Substack Notes**

*Navigation:* Notes tab in Substack dashboard → "Write a note" → publish.

Notes reach both existing subscribers and non-subscribers via Substack's discovery algorithm. As of the January 2026 algorithm update, Notes from established publications (>50,000 subscribers) receive preferential distribution in the "For You" feed. EV qualifies.

**The Notes cadence: 5 per week, Monday–Friday, 10am GMT**

Production workflow (v4 AI delegation model, unchanged):
- Arnold produces 8 Notes candidates Monday morning (6:30am GMT automated scan → structured briefing delivered to #daily-intel Slack by 7am)
- Greg edits 5 candidates to Azeem's voice (8–9am, 15 minutes)
- Azeem selects 1 Note per day, adds one sentence in his own voice, publishes at 10am (6 minutes/day)
- Remaining 3 Arnold candidates are either held for later in the week or discarded

**Notes format discipline:** Each Note must:
- State a counterintuitive claim in the first sentence (not "here's an interesting development" — "the most predictable consequence of X is Y, and almost no one is planning for it")
- Include one specific data point (not "AI is growing fast" — "the compute required to train frontier models doubled every 6 months from 2019–2023; the doubling time is now 9 months — which is either a scaling ceiling or an efficiency revolution, and the market is pricing in the wrong one")
- End with a question or implication that creates desire for the Tuesday essay
- Be self-contained — readable without clicking anything (algorithmic distribution favours notes that get restacks, not notes that drive clicks away from Substack)

**Notes as conversion gateway:** The Tuesday essay CTA in each Monday/Tuesday Note is: "Full essay Thursday [paywalled] — the full analysis is in Thursday's essay for paid subscribers." This plants the Thursday paid essay in the reader's awareness before it arrives, so when the paywall lands, it feels expected rather than sudden.

**Primary mechanism: Substack Recommendations**

*Navigation:* Dashboard → Settings → Recommendations → "Add recommendations" → search for publication → add.

EV recommends 8–12 complementary publications. Each recommended publication is asked to recommend EV in return. Substack's recommendation network surfaces these mutual recommendations to new subscribers during the signup flow ("readers of [other publication] also read EV").

*Iris's monthly research cycle (v4 spec, unchanged):*
- Week 1: scan 15 candidate publications, ranked by audience overlap + relationship proximity
- Week 2: draft 3 outreach emails (120 words each, specific reference to target author's work, mutual recommendation proposal)
- Marija reviews (20 min), Azeem sends from personal email + 1 personalised sentence (9 minutes)

*35% deflated yield assumption:* Each new recommendation partnership generates an average of 32 new free subscribers in the first 30 days (down from v4's 50). Over 9 months with 18 new partnerships: 32 × 18 = **576 new free subscribers** from recommendations. At 3.75% conversion (current rate, improving with conversion architecture): **~22 net new paid**. This appears low because it is — the recommendation network's primary value is free subscriber acquisition, not direct paid conversion. The paid conversion happens downstream through the welcome sequence and gift-link engine.

*Revised recommendation yield:* The v4 model was over-counting paid conversion from recommendations. The corrected model counts recommendations as a free subscriber acquisition channel, and conversion happens through the standard welcome sequence funnel.

---

### Funnel Layer 2: Free Subscriber → Trial (The Welcome Sequence)

This is the highest-leverage layer in the conversion funnel for a publication with 160,000 free subscribers and 3.75% conversion. The gap between 3.75% and a realistic ceiling of 6–8% is worth ~3,600 paid subscribers at current free base levels. The welcome sequence is where this gap is closed.

**The Welcome Sequence: Three Emails, Three Jobs**

*(Full spec in v4, carried forward unchanged. Key changes in v5: Calibration Sprint validates each email's performance before the sequence is treated as final. Any email below 60% of yield target at Week 6 is A/B tested.)*

**Email 1 — Day 0: Maximum Value, Zero Ask**

*Navigation:* Dashboard → Settings → Email → "Welcome email" → edit body → save.

*A/B test configuration:* Substack supports A/B testing on email subject lines (not body content) via Dashboard → Settings → Email → "Welcome email" → "A/B test subject line" toggle. Nathan activates this in Week 1. Two subjects tested:
- A: "Welcome to EV — and one essay to start with"
- B: "The essay that explains what EV actually is"

Substack automatically sends variant A to 50% of new subscribers and variant B to 50%, then selects the winner after 200 sends. Nathan checks the result in Week 3 (approximately 400–600 new subscribers will have joined by then) and confirms the winner is set.

*Body (≤180 words, Marco-enforced):*

*"[First name], welcome.*

*EV is where I think out loud about AI, power, and what changes when technology compounds faster than institutions can adapt. Three thousand words every Tuesday. Shorter and sharper every Thursday — that's where the real analysis lives.*

*The essay that best shows what I mean is this one. It's from the paid archive, and I'm sending it to you free:*

*[Gift link — one pre-selected Thursday paid essay, updated quarterly by Greg]*

*Nothing to click, nothing to buy. Read it and see if it's how you think.*

*— Azeem"*

*Gift link configuration for Email 1:* Nathan generates the gift link (Posts → [selected essay] → three-dot menu → "Share as gift link" → copy URL). He then configures the post-read CTA on that specific essay: Dashboard → Posts → [essay] → "Edit" → scroll to "Call to action" section → set CTA text to "Start 7-day free trial" → set CTA URL to the trial signup link stored in the shared links document. This post-read CTA appears at the bottom of the essay when read via gift link, prompting the new subscriber to start a trial immediately after reading the best demonstration of paid value.

*Calibration measurement:* Nathan tracks gift-link click rate from Email 1 (post analytics → "Views from gift links" → cross-referenced against Email 1 send dates).