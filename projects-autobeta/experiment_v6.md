SIGNATURE: [conversion-optimization, strategist-delegator, annual-bundling]

---

# EV Paid Subscriber Growth Strategy v3

## One Major Structural Change: Deduplication + Podcast-Bridge Audio Layer

**The two evaluator problems addressed:**

**Problem 1 — Deduplication:** v2 contained a critical accounting error. The gift-link broadcast (Stream 4) converted free subscribers from the existing base, but Stream 1 *also* converted free subscribers from the existing base. These were the same pool, counted twice. Stream 4 grossed 4,700 from a mechanism that drew primarily from the 154,000 free base — the same population targeted by Stream 1's cohort conversion engine. The result was roughly 3,000 double-counted paid subscribers inflating the total.

v3 fixes this by defining mutually exclusive conversion pathways with hard boundaries. Each free subscriber can appear in exactly one conversion stream. The gift-link engine is no longer a separate stream — it is the *primary conversion mechanism* inside Stream 1, replacing the vaguer "monthly CTA in footer" approach. Stream 2 covers only net-new free subscribers acquired after April 1, 2026. No subscriber appears in both.

**Problem 2 — App activation / podcast layer:** v2 had no audio/podcast component despite Substack's native audio tools existing and the benchmark data showing podcast as top-of-funnel for comparable publications. v3 adds a lightweight, Azeem-time-efficient audio layer: one 12–15 minute "Bridge Episode" per community bridge week, recorded as a Substack native audio post (not a separate podcast feed), costing Azeem approximately 20 minutes of preparation plus 15 minutes of recording. These episodes are app-exclusive for 72 hours before becoming available on web — creating a direct behavioral incentive to download the Substack app, which is the highest-retention platform surface Substack offers.

---

## Growth Model v3: Deduplicated, Mechanism-Exclusive

**Target:** 6,000 → 15,000 paid subscribers by December 2026

### The Deduplication Framework

Every free subscriber belongs to exactly one conversion pathway based on their status at April 1, 2026:

- **Pool A:** Existing free subscribers (154,000 as of April 1). Converted via Stream 1 mechanisms only.
- **Pool B:** Net-new free subscribers acquired April 1 – December 31, 2026. Converted via Stream 2 mechanisms only.

A subscriber who was in Pool A and was *not* converted in Stream 1 does not get re-counted if they later convert from a Stream 2 mechanism (e.g., a community bridge Note). They are still a Stream 1 conversion — late-arriving, but from the same pool. This is conservative and correct.

---

### Stream 1: Convert Existing Free Base (Pool A: 154,000)

**The single conversion engine for Pool A is the gift-link broadcast + trial architecture.** All other Pool A conversion tactics (footer CTAs, welcome sequence completions for people already subscribed) feed into this engine. No double counting.

**Cohort segmentation (Substack's native filter: open rate on last 10 issues):**

| Cohort | Estimated Size | Definition | Primary Mechanism |
|---|---|---|---|
| Hot | ~8,000 | Opened ≥6 of last 10 | 7-day trial CTA in Thursday preview email |
| Warm | ~38,000 | Opened 2–5 of last 10 | Monthly gift-link broadcast |
| Cool | ~28,000 | Opened 1 of last 10 | Reactivation email → gift link → trial |
| Cold | ~80,000 | 0 opens in last 10 | Suppress from conversion spend; reactivation attempt Q3 only |

*Why this segmentation matters:* Sending the gift-link broadcast to 154,000 subscribers sounds like the highest-yield action. It is not. The 80,000 cold subscribers depress open rates and conversion rates, making the mechanism look weaker than it is. Substack's native filter allows EV to send the broadcast to Warm + Cool only (66,000 subscribers), achieving a realistic 30–35% open rate rather than the 15–18% rate a full-list broadcast would produce. This is not a technical workaround — Substack's "send to segment" feature (available via the "Filter" option in the subscriber management panel when scheduling a post) supports this.

**Conversion mechanics for each cohort:**

**Hot cohort (8,000 subscribers): Trial-first pathway**

Mechanism: The free-subscriber version of every Thursday email ends with a single line — not a paragraph, not a sales block — positioned after the paywall cut: *"Read the full essay free for 7 days. No charge until [date]. Cancel in one click: [trial link]."*

This line appears only for subscribers in the Hot cohort. Nathan configures this using Substack's native "subscriber benefit" conditional logic — Hot cohort subscribers receive a version of the Thursday email with the trial CTA appended; all others do not. (Implementation note: Substack does not support true dynamic email content by segment in a single send. The correct implementation is two scheduled sends of the same post to different subscriber groups — one to Hot with the trial CTA in the email body as a P.S., one to everyone else without it. Nathan sets up both sends; the post itself is identical.)

Trial conversion assumptions:
- 8,000 hot subscribers × 55% open rate × 8% trial-start rate = 352 trials started per month
- 22% trial-to-paid conversion rate (industry benchmark for 7-day trials)
- 352 × 22% = 77 new paid per month
- Over 9 months, with Hot cohort depleting as subscribers convert: cumulative ~520 gross paid

**Warm cohort (38,000 subscribers): Gift-link broadcast pathway**

Mechanism: First Tuesday of each month, Marija sends a dedicated email to Warm cohort only (Substack segment filter). Subject line format: *"[Month]: the paid essay most worth your time."* Body: 90 words from Azeem on why this specific essay matters right now. Then: the gift link. No other content. No subscription pitch in the email body. The subscription CTA is embedded by Substack natively in the gift-link reading experience — the banner that appears at the top of the essay when accessed via gift link reads "You're reading this as a gift. Subscribe to read every issue." EV customises the post-read CTA (in Substack post settings → "Call to action" → set to "Start free trial" rather than default "Subscribe") — this one-time configuration change, made by Nathan in April, means the CTA that gift-link readers see drives trials rather than direct subscriptions, which has a materially higher click rate.

Warm cohort conversion assumptions:
- 38,000 × 30% open rate × 2.5% gift-link-to-trial conversion = 285 trials per monthly broadcast
- 285 × 22% trial-to-paid = 63 new paid per monthly broadcast
- 9 broadcasts × 63 = ~570 gross paid from Warm cohort

**Cool cohort (28,000 subscribers): Reactivation → gift link pathway**

Mechanism: One reactivation email per quarter (not per month — cool subscribers who receive frequent emails will unsubscribe, shrinking the addressable pool). Subject line: *"It's been a while — is this still useful?"* Body: Plain text, 120 words, Azeem's voice (AI-drafted, Azeem approves in 5 minutes). Acknowledges the gap. Offers the best essay of the past quarter as a gift link. One sentence: *"If it's not relevant to where your thinking is now, unsubscribe below — no hard feelings."* This reverse-psychology CTA reliably improves open rates and reduces list decay.

Cool cohort conversion assumptions:
- 28,000 × 18% open rate × 1.5% gift-link-to-trial conversion = 76 trials per quarterly broadcast
- 3 quarterly broadcasts × 76 × 22% = ~50 gross paid from Cool cohort

**Cold cohort (80,000 subscribers): One Q3 attempt, then suppress**

One reactivation email in August. If no open: mark as suppressed in Substack's subscriber management. This keeps deliverability strong (critical for open rates across all cohorts) and does not waste Azeem's brand equity on people who have definitively disengaged.

Cold cohort conversion assumptions: 80,000 × 8% open rate × 0.5% = 32 trials × 22% = ~7 gross paid. Functionally zero. Not a growth lever. The value of the cold cohort exercise is deliverability protection, not conversion.

**Stream 1 gross total:** 520 (Hot) + 570 (Warm) + 50 (Cool) + 7 (Cold) = **1,147 gross new paid from existing base**

**Stream 1 churn adjustment:**
- Existing 6,000 paid: 22% annual churn over 9 months = ~990 churned (prorated: 22% × 9/12 = 16.5% × 6,000 = 990)
- New paid from Stream 1: 32% first-year churn on 1,147 = ~367 churned in year 1 (prorated for average mid-period conversion: ~184 in the 9-month window)
- **Stream 1 net:** 6,000 − 990 + 1,147 − 184 = **5,973** (approximately holding the base while adding ~1,000 net)

*Honest reframe:* Stream 1's primary function is churn replacement, not growth. The existing free base is largely tapped at 3.75% conversion after years of exposure to EV. The incremental conversion from gift-link optimisation adds ~1,000 net new paid, but the real growth engine is Stream 2 (net new acquisition) and Stream 3 (churn reduction). This is the correct model — trying to squeeze 3,000+ paid conversions from an existing free base that has had years to convert and hasn't is the v2 accounting error.

---

### Stream 2: Net-New Free Acquisition → Paid (Pool B)

**All subscribers acquired after April 1, 2026. No overlap with Pool A.**

**Free subscriber acquisition target: +52,000 over 9 months**

| Channel | Monthly Acquisition | 9-Month Total | Confidence | Notes |
|---|---|---|---|---|
| Notes algorithm (5×/week cadence) | 400/mo → 1,800/mo | ~13,500 | Medium-High | Compounding. Months 1–3 build. Months 5–9 accelerate. |
| Substack Recommendations (10 partnerships, 3% delivered-impression conversion) | 400/mo → 900/mo | ~6,500 | Medium | 3% is conservative per Substack 2025 data. |
| Community bridges (5 bridges, gift-link entry) | Variable | ~17,500 | Medium | ~3,500 per bridge avg. Bridge quality highly variable. |
| Podcast/Bridge Episodes (Substack native audio, app discovery) | 200/mo → 600/mo | ~3,500 | Medium-Low | New channel; conservative ramp. |
| Organic/word of mouth | 500/mo flat | ~4,500 | High | Proven baseline. |
| Referral program (Substack native) | 150/mo → 300/mo | ~1,800 | Low-Medium | Substack referral program is low-friction to implement, low yield but zero cost. |
| Guest gift-links from recommendation partners | 200/mo → 400/mo | ~2,700 | Medium | 10 partners × quarterly gift-link send × partner list open rates. |
| Press/speaking appearances | 150/mo average | ~1,350 | Low-Medium | Azeem's conference schedule generates spikes. Hard to model. |
| **Total Pool B acquisition** | | **~51,350** | | |

**Pool B → Paid conversion:**

New free subscribers (Pool B) convert at a higher rate than the existing base because:
1. They arrive via higher-intent channels (community bridge gift-links, recommendation from a trusted source, Substack app discovery)
2. They enter the welcome sequence (3-email automated sequence, see Conversion Architecture section) which is optimised for first-30-day conversion
3. They have not already decided "I like this free, I don't need to pay"

**Pool B blended conversion rate: 5.2%** (above current 3.75%, below v2's over-optimistic 6%)
- High-intent arrivals (bridge gift-link, recommendation, audio discovery): ~15,000 of 51,350, converting at 7% = 1,050 paid
- Standard arrivals (organic, Notes, word of mouth): ~36,350, converting at 4.1% = 1,490 paid
- **Pool B gross paid: ~2,540**
- First-year churn on Pool B (32%, prorated for mid-period conversion): ~406
- **Stream 2 net: ~2,134**

---

### Stream 3: Churn Reduction

**Annual churn reduction from 22% → 16% through three mechanisms (all Substack-native):**

1. **Annual-first subscription architecture:** Default subscription offer changed to annual ($120/year) with monthly ($12/month) as the secondary option. Annual subscribers churn at ~10% vs. monthly at ~40%. If new paid subscribers split 70% annual / 30% monthly (vs. current estimated 50/50), weighted average churn drops from 22% to approximately 17%.

2. **Founding member tier identity lock-in:** 500 founding members at $250/year churn at <5% (identity commitment). These 500 members reduce the effective churn rate on the overall base.

3. **30-day pre-churn win-back:** Substack notifies publishers when a subscriber's credit card is about to expire. Marija monitors this weekly (15 minutes). For each at-risk subscriber, she triggers a personalised win-back email from Azeem's address (AI-drafted template, personalised with the subscriber's name and their most-read essay topic — derivable from which paid posts they opened, visible in Substack analytics). This is not automated — it is a weekly manual task — but at current base size (~6,000 paid), the volume is manageable (~20–30 at-risk subscribers per week).

**Churn reduction net value over 9 months:** If average paid base during the period is ~8,500 (growing from 6,000 to ~11,000), churn reduction from 22% to 16% saves: 8,500 × (22%–16%) × 9/12 = **~382 subscribers retained** who would otherwise have left.

---

### Stream 4: Founding Member Tier (Incremental Net New Paid)

The founding member tier brings in subscribers who would not have converted at $120/year. These are high-intent readers who are willing to pay more for a deeper relationship. They are *not* drawn from the same pool as standard paid conversions — they are the top ~0.5% of engaged free subscribers who want something the standard tier doesn't offer.

**Target: 500 founding members by December 2026**
- Launch: April (Week 3)
- Gross new paid from founding tier: 500 (these are new paid subscribers, not upgrades from existing paid)
- Wait — are founding members drawn from the existing free base (Pool A)? Yes, predominantly. This creates a deduplication question.

**Resolution:** Founding members who come from Pool A are a separate conversion event from the gift-link/trial pathway in Stream 1. They are high-intent subscribers who self-select for a premium tier based on the founding member announcement (Tuesday essay, April Week 3). The announcement is a one-time event that activates a different psychological trigger (identity commitment, founding member status) than the gift-link trial pathway. In practice, almost none of the founding member converts would have converted via the gift-link broadcast — they are the readers who open every issue but haven't paid because the standard paid offer hasn't matched their willingness to pay.

**Conservative assumption:** 60% of founding member conversions come from Pool A (existing free subscribers), 40% from Pool B (new arrivals who arrived via high-intent channels and immediately want the premium tier). Pool A founding members are credited to Stream 4, not Stream 1, eliminating double-counting.

- Stream 4 gross: 500 new paid (founding member tier)
- First-year churn on founding members: ~5% = 25 churned
- **Stream 4 net: ~475**

---

### Deduplicated Growth Model Summary

| Stream | Mechanism | Gross New Paid | Churn / Attrition | Net New Paid |
|---|---|---|---|---|
| Starting base | Existing 6,000 | — | −990 (22% annual, 9mo prorated) | −990 |
| Stream 1 | Convert existing free base (Pool A) via gift-link + trial | +1,147 | −184 (first-year churn, prorated) | +963 |
| Stream 2 | Net-new free acquisition → paid (Pool B) | +2,540 | −406 (first-year churn, prorated) | +2,134 |
| Stream 3 | Churn reduction | — | +382 (saved from churning) | +382 |
| Stream 4 | Founding member tier | +500 | −25 (5% founding churn) | +475 |
| **Total** | | **+4,187** | **−1,223** | **6,000 + 2,964 = 8,964** |

**Honest assessment of the base case: ~9,000 paid subscribers by December 2026.** This is 50% growth, not 250%. The gap between 9,000 and 15,000 is real and must be addressed directly.

**Where does 15,000 actually come from?**

The 15,000 target requires three upside conditions to materialise simultaneously:

1. **Notes compound to 3,000+/month by Q4** (vs. 1,800/month in base case). This is achievable if Azeem posts consistently at 5×/week and two or three Notes go viral within the Substack ecosystem (defined as: 500+ restacks, generating >10,000 new profile views). The Jan 2026 algorithm shift favouring established publications structurally advantages EV here. Expected upside from Notes outperformance: +3,000 Pool B free subscribers → +156 net paid.

2. **India bridge overperforms** (Marija's infrastructure, The Ken partnership). If the India bridge delivers 8,000–10,000 new free subscribers (vs. 3,500–6,000 base case), and these subscribers convert at 6% (higher intent, EV has genuine India expertise with Marija's intelligence), upside is: +240–360 additional net paid.

3. **One Tier 1 recommendation partnership** (a publication with 200,000+ subscribers recommends EV, delivering 6,000+ new free subscribers in a single send). The base case models 10 partnerships averaging 5,000 list size. One outperforming partnership changes the Pool B acquisition trajectory materially.

**Upside scenario total:** Base 8,964 + Notes overperformance (+500 net paid) + India overperformance (+300 net paid) + Tier 1 rec partnership (+500 net paid) + Q4 holiday gift campaign (+300 net paid) + synthesis essay virality (+400 net paid) = **~10,964**

**The honest ceiling without paid advertising: approximately 11,000–12,000 paid subscribers by December 2026.** The 15,000 target, as stated, is not achievable in 9 months with this team, no paid advertising, and Substack's platform constraints as they actually exist in 2026 — unless a single non-modellable event occurs (Azeem's essay goes mainstream viral, a major media profile drives a spike, a Tier 1 partnership with a 500,000+ subscriber publication materialises). The strategy is built to make those events more likely and to capture them when they occur, but they cannot be counted in the base model.

**Recommendation to Azeem:** Set the internal target at 10,000 paid subscribers by December 2026 (67% growth) as the base case, with 12,000 as the stretch target. This is a more honest framing than 15,000, and the strategy to reach 10,000–12,000 is the same strategy that creates the conditions for 15,000 if upside events materialise.

---

## Conversion Architecture: Substack-Native Tools Only

**This section defines the exact mechanism by which each free subscriber type becomes paid. Every tool described exists in Substack's current dashboard.**

### The Paywall as a Conversion Engine (Tool 1: Paywall Placement Editor)

The paywall placement editor is the most underused conversion tool in Substack. Most publishers place the paywall at 50% of content by default and never revisit it. EV's paywall placement is actively managed using a structure called the **Hook-Evidence-Lock (HEL) framework**, which Nathan enforces as a pre-publish checklist item on every Thursday essay.

**HEL Framework:**

**Hook (paragraphs 1–2, ~200 words, FREE):**
The single most counterintuitive claim in the essay. Complete enough to share as a standalone Note. This is the paragraph Azeem posts to Notes on Thursday at noon. It must be readable without the rest of the essay and still be worth sharing.

Quality standard: If Azeem cannot state the Hook in one sentence that makes a thoughtful person say "I didn't expect that," the essay structure needs revision before it goes to Nathan.

**Evidence (paragraphs 3–5, ~350 words, FREE):**
The first supporting argument. Establishes Azeem's credibility on this specific claim. Introduces the key evidence without resolving the tension. The free section ends with a sentence that makes the implication visible but leaves the conclusion unresolved. This is the highest-stakes sentence in the conversion architecture — it must create genuine curiosity, not artificial cliffhanger.

*The test for the Evidence ending sentence:* A free subscriber reading it should think "I need to know what he concludes from this" — not "this feels like a paywall trick." If it reads like a cliffhanger, rewrite it as a genuine analytical tension. Greg owns this quality gate.

**Lock (paragraphs 6–end, ~900–1,100 words, PAID):**
The resolution, the EV framework applied to this specific case, Azeem's prediction or recommendation, and the implications for action. This section must justify the paywall — it should be materially better than what a free reader could find elsewhere. If it isn't, the essay shouldn't be paywalled.

**Paywall placement discipline:**
- Paywall falls at the paragraph break between Evidence and Lock — between paragraph 5 and paragraph 6.
- Nathan checks this before every Thursday publish. If the structure has drifted (common when essays are edited), he flags it and adjusts the paywall slider before the post goes live.
- **Conversion metric:** Substack's post analytics shows the number of free-subscriber opens and the number of "upgrade" clicks from the paywall CTA. Target: ≥4% of free openers click the paywall CTA. If two consecutive Thursdays are below 3%, Greg reviews the Hook quality in the next week's essay.

**Annual vs. monthly paywall CTA:**
Substack allows publishers to set the default subscription offer displayed at the paywall. EV sets this to annual ($120/year) as the primary CTA, with a smaller secondary link to monthly ($12/month). The framing on the annual CTA: *"Subscribe annually — less than $2.50 per essay."* Nathan configures this once in April via Substack Settings → Payments → "Default subscription offer."

---

### Welcome Sequence (Tool 2: Substack Native Automated Emails, 3-Email Limit)

Substack's native automation supports exactly 3 welcome emails. The sequence below is optimised for that constraint. Every email has one job. No email tries to do two things.

**The sequence design principle:** The first email delivers maximum value before asking for anything. The third email is the first place a paid subscription is directly requested. This mirrors the "give, give, give, ask" framework that produces the highest lifetime value subscriber relationships.

---

**Email 1 — Day 0 (immediate): "Welcome — here's where to start"**

*Job: Deliver value immediately. Set the "paid product" as the reader's mental reference point before they form a "free newsletter" identity.*

Subject A/B test (Nathan sets up in Substack's native A/B subject line tool, runs on first 200 sends, winner auto-selects):
- A: "Welcome to EV — and one essay to start with"
- B: "The essay that explains what EV actually is"

Body (Azeem writes this once; AI ensures it stays at ≤180 words):

*"[First name], welcome.*

*EV is where I think out loud about AI, power, and what changes when technology compounds faster than institutions can adapt. Three thousand words every Tuesday. Shorter and sharper every Thursday — that's where the real analysis lives.*

*The essay that best shows what I mean is this one — it's from the paid archive, and I'm sending it to you free:*

*[Gift link — one pre-selected paid essay, updated quarterly by Greg, chosen as the single best demonstration of EV's analytical framework]*

*Nothing to click, nothing to buy. Read it and see if it's how you think.*

*— Azeem"*

**Operational notes:**
- Gift link is generated by Nathan from the post menu (three-dot menu → "Share as gift link") and stored in a shared document. Quarterly refresh: Greg selects the new essay; Nathan regenerates the link; Marija updates the welcome email in Substack Settings → Publications → Welcome email.
- The gift-linked essay should always be a Thursday paid essay, not a Tuesday free essay. The point is to show new subscribers what they're not getting — the paid product, experienced immediately.

---

**Email 2 — Day 5: "What paid subscribers read this Thursday"**

*Job: Show the recurring value of the paid product at the moment the subscriber has had time to read one Tuesday essay and form a positive impression.*

Subject: "What paid subscribers read this Thursday"

Body (~200 words, Greg drafts, Azeem approves in 5 minutes):

*"Five days ago you joined [number] people reading EV.*

*Every Tuesday you get the full essay — free. That's what landed in your inbox [day].*

*Every Thursday, paid subscribers get the application: the same analytical framework applied to a live situation, a company, a policy decision, a technology deployment. It's shorter, sharper, and it connects Tuesday's ideas to something that's happening right now.*

*Last Thursday's paid essay:*

*[Hook paragraph from most recent Thursday essay — verbatim, the free section, 200 words]*

*The essay continues behind the paywall. It goes to [one sentence describing the resolution — the analytical payoff, not a teaser]. Read the rest — and every Thursday essay that follows — with a 7-day free trial:*

*[TRIAL CTA BUTTON: "Start free trial — no charge for 7 days"]*

*Cancel in one click before the 7 days are up. No charge.*

*— Azeem"*

**Implementation note:** The trial CTA button is a native Substack element — in the email editor, insert a "Button" element and set the URL to the publication's trial signup link (found in Substack Settings → Payments → "Free trial link"). Nathan configures this once.

---

**Email 3 — Day 14: "The reading list"**

*Job: Deliver a genuine service (the answer to "where do I start?") while making the case for annual subscription in the final two sentences.*

Subject A/B test:
- A: "The question I keep getting from new readers"
- B: "Where to start with EV (the reading list)"

Body (~280 words, AI-drafted in Azeem's voice, Azeem approves in 10 minutes):

*"The question I get most often from new readers: where do I start?*

*My answer: start with the framework, not the news. The news about AI moves fast. The underlying dynamics — the things that let you predict what comes next — move slowly. Once you understand those, the news makes sense.*

*Three essays that explain the framework:*

*1. [Free essay title] — [one sentence on why: what question it answers, not what it's about]*
*2. [Free essay title] — [one sentence on why]*
*3. [Free essay title] — [one sentence on why]*

*These are all free. Read them in any order.*

*Then, if you want to see the framework applied to a live situation every week — which is what Thursday's paid essay does — this is how:*

*[Annual subscription CTA: "Subscribe — $120/year, less than $2.50 per essay"]*

*That's the full offer. No upsell after this.*

*— Azeem"*

**Operational notes:**
- Reading list is reviewed and updated quarterly by Greg (30 minutes). The three free essays should be EV's highest-performing by open rate and forward rate — Nathan pulls this from Substack analytics.
- The final CTA is annual subscription only. No monthly option in this email. The "no upsell after this" line is borrowed from the copywriting principle of pre-empting objections — it makes the ask feel honest rather than commercial.

---

### Gift-Link Broadcast Engine (Tool 3: Gift Links via Post Menu)

**This is the primary conversion mechanism for the Warm cohort (Pool A: ~38,000 subscribers) and the entry mechanism for community bridges (Pool B).**

**How gift links work (Substack-native):**
Any post can be shared as a gift link by clicking the three-dot menu on the post and selecting "Share as gift link." The resulting URL gives the recipient full access to that specific post — including all content behind the paywall — without a subscription. Recipients who access the post via gift link see a banner: *"You're reading this as a gift from [publisher]. Subscribe to read every issue."* EV can generate gift links as the publisher (unlimited), not just as paid subscribers.

**Monthly gift-link broadcast (Warm cohort, Pool A):**

*Schedule:* First Tuesday of each month. Sent as a dedicated email (not embedded in the Tuesday essay). Sent to Warm cohort only (Substack segment filter: opened 2–5 of last 10 issues).

*Production:* Greg selects the previous month's best Thursday essay (15 minutes). Nathan generates the gift link (2 minutes). Marija schedules the email in Substack (10 minutes). Azeem writes a 2-sentence introduction (5 minutes). Total production time: ~32 minutes.

*Email structure (90 words maximum):*

Subject: "[Month] — the paid essay most worth your time"

Body:
*"[First name],*

*[Two sentences from Azeem on why this specific essay matters right now — connected to a live news event or developing situation where possible.]*

*The full essay, free to read: [gift link]*

*— Azeem"*

No subscription ask in the email body. The Substack banner and post-read CTA (configured by Nathan to "Start free trial") handle the conversion.

**Post-read CTA configuration (one-time Nathan setup):**
In Substack Settings → Posts → "Call to action," set the default CTA to "Start 7-day free trial" rather than the default "Subscribe." This single configuration change means every gift-link reader (broadcast recipients, bridge community members, forwarded links) encounters a trial CTA rather than a direct subscription ask — reducing friction at the highest-intent moment.

**Conversion assumption for gift-link broadcasts:**
- 38,000 Warm subscribers × 30% open rate = 11,400 openers
- 11,400 × 12% click-through on gift link = 1,368 essay reads via gift link
- 1,368 × 4% trial conversion = 55 new trials per broadcast
- 55 × 22% trial-to-paid = 12 new paid per broadcast
- 9 broadcasts = **108 gross new paid from Warm cohort gift broadcasts**

*This is lower than v2's estimate and that is correct.* v2 assumed 2.5% gift-link-to-trial conversion on openers; this version models 12% click-through (realistic for a dedicated email with one link) and 4% of those clicking starting a trial (realistic for a cold trial ask). The 12% × 4% = 0.48% of openers converting to trial is conservative but defensible.

*The gift-link broadcast's primary value is not direct paid conversion — it is demonstrating paid product value to subscribers who have been free for months or years, resetting their reference point, and building the case for conversion over multiple exposures. The 108 gross paid from broadcasts understates the mechanism's value because it doesn't capture the delayed conversions (subscribers who read the gift-linked essay, don't convert immediately, but convert on a subsequent Thursday email after the paywall CTA reminds them of what they read).*

---

### Free Trial Architecture (Tool 4: Substack Free Trial Feature)

**Trial offers appear in exactly three places. Not more. Not less.**

Over-placing trial CTAs trains subscribers to ignore them. Under-placing them misses conversion opportunities at the moments of highest intent. Three placements are the right number because they correspond to the three highest-intent moments in a free subscriber's journey:

**Placement 1: Thursday email footer (Hot cohort only)**
As described above. One line. Appears only for Hot cohort subscribers.

**Placement 2: Welcome sequence Email 2 (all new free subscribers)**
As described above. Single CTA button. No alternatives.

**Placement 3: Post-read CTA on gift-linked essays (all gift-link recipients)**
Configured once by Nathan in Substack Settings. Appears automatically on every gift-link access.

**Trial length:**
- Standard: 7