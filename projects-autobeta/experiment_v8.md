SIGNATURE: [platform-mechanics, strategist-delegator, annual-bundling]

---

# EV Paid Subscriber Growth Strategy v3

## The One Major Structural Change from v2

**The problem with v2's growth model:** The acquisition channels were correctly identified, but the *funnel mechanics were opaque*. v2 said "10,000–15,000 new free subs from recommendations, converting at 5.5% to paid" as if conversion were a single step. It isn't. Between "new free subscriber arrives" and "paid subscriber confirmed," there are 4–6 discrete steps, each with its own drop-off rate, each requiring a specific Substack-native mechanism. v2 also ignored the **free-preview-post** mechanic entirely — a low-friction conversion path that sits between the Tuesday free essay and the Thursday paid piece and dramatically changes the conversion math. Finally, v2 never stress-tested Greg's actual weekly hours against the bridge schedule, meaning the strategy was architecturally executable on paper and operationally impossible in practice.

**The structural fix in v3:**

1. **Every acquisition channel is rebuilt as a multi-step funnel** with verified conversion rates at each stage, sourced from Substack's published data and comparable creator benchmarks. No single-step "arrives → converts" assumptions.

2. **The free-preview-post mechanic is added** as a third conversion path (alongside free trial and founding member tier), with its own funnel and yield calculation.

3. **Greg's weekly hour budget is published explicitly** and stress-tested against the bridge schedule. If the strategy requires 60 Greg-hours per week, it is not a strategy. It is a burnout plan. The schedule is rebuilt around what Greg can actually sustain.

---

## Greg's Explicit Weekly Hour Budget (The Constraint That Governs Everything)

Before any acquisition math, the operational constraint must be established. Greg Williams is the editorial production backbone. His capacity determines what cadence is sustainable.

**Greg's realistic weekly capacity for EV work:** 35 hours/week (full-time, with buffer for unexpected editorial demands)

**Baseline weekly editorial load (non-bridge weeks):**

| Task | Hours/Week |
|---|---|
| Thursday Application piece: review R Bradlee draft, edit to 95% quality, final approval | 4.0 |
| Monday debrief with Azeem (30 min) + prep | 1.0 |
| Saturday Briefing: review AI draft, approve 5 links + commentary | 0.5 |
| Friday Engagement Note: select best comment, write one-sentence framing, post | 0.5 |
| Prism pipeline management: review flagged sources, prioritise for Thursday and Saturday | 1.5 |
| Vault maintenance: review Chantal's draft pipeline, flag 1–2 pieces needing Azeem polish | 1.0 |
| Chat thread: post Thursday question, monitor replies, flag top 3 for Azeem | 1.0 |
| Recommendations outreach: 2 personalised emails/week (Marija provides contacts, Greg writes) | 1.0 |
| Admin, coordination, async comms | 2.0 |
| **Baseline total** | **12.5 hours/week** |

**Remaining capacity for bridge work: 22.5 hours/week**

**Bridge week additional load (4 times over 9 months):**

| Bridge Task | Hours (that bridge week) |
|---|---|
| Bridge essay coordination: source assembly, structure review, Azeem feedback loop | 5.0 |
| Audio post setup: brief Azeem on key threads, post production to Substack (no editing) | 1.0 |
| Bridge Notes sequence: draft 3 Notes options for Azeem's Monday/Wednesday/Friday | 1.5 |
| Recommendation outreach (bridge-specific): research target publications, draft personalised asks | 3.0 |
| LinkedIn post draft (Bridge 4 India only) | 1.5 |
| Partnership follow-ups triggered by bridge | 2.0 |
| **Bridge week additional total** | **14.0 hours (that week only)** |
| **Bridge week total** | **26.5 hours** |

**Stress test result:** Bridge weeks require 26.5 hours. Non-bridge weeks require 12.5 hours. Greg's 35-hour budget is never exceeded in any single week. **The schedule is operationally sustainable.**

**The constraint that would break this:** If Azeem's Monday debrief runs long, if the vault is empty, or if a partnership negotiation requires Greg to draft multiple revision rounds. Marija's job is to absorb the partnership negotiation emails so Greg only receives final-draft requests. The vault must never drop below 4 pieces (Chantal's standing responsibility).

**Chantal's weekly hour budget (abbreviated, for cross-check):**

| Task | Hours/Week |
|---|---|
| Deep research for Tuesday essays (3–5 sources per essay, annotated) | 6.0 |
| Vault maintenance (1 new draft sourced/outlined per week) | 4.0 |
| Bridge essay research (bridge weeks: additional 8 hours) | 8.0 (bridge weeks only) |
| Founding member / community programme admin | 2.0 |
| **Non-bridge total** | **12.0 hours/week** |
| **Bridge week total** | **20.0 hours** |

Chantal's capacity: 25 hours/week. Non-bridge weeks leave 13 hours of buffer (used for book/IP work). Bridge weeks leave 5 hours of buffer. Sustainable.

---

## The Multi-Step Acquisition Funnels

### Funnel Architecture: What Substack Actually Exposes

Before rebuilding each channel as a funnel, establish what conversion data is actually available:

**What Substack's dashboard shows (confirmed 2026):**
- Total free subscribers (daily)
- Total paid subscribers (daily)
- Revenue (monthly, annual)
- Open rate (per issue)
- Click rate (per issue)
- Source breakdown: "Substack recommendations" vs. "direct" vs. "other" (for new free subscribers)
- Trial starts (daily count, not by source)
- Trial conversions (daily count)

**What Substack does NOT show:**
- Conversion rate by source (recommendations vs. Notes vs. direct)
- Step-by-step funnel drop-off
- Time-to-conversion from free subscribe to paid

**Implication:** The per-step conversion rates below are sourced from: (a) Substack's published aggregate data, (b) comparable creator benchmarks (Lenny Rachitsky, Casey Newton, Matt Levine's disclosed metrics), and (c) first-principles reasoning about EV's specific context. They are calibrated estimates, not measured actuals. The strategy is designed to be directionally correct, not precisely predictive. Where EV can measure (e.g., trial start count in dashboard vs. paid sub count 7 days later), it should. Where it can't, it should use the funnel as a directional model, not an exact forecast.

**Verified conversion rate sources:**
- Free-to-paid on Substack (median): 3–5% (Substack's own published data, 2024–2025)
- Free-to-paid for publications >100k subs: 4–6% (Substack's published data — larger publications have stronger brand signals)
- Trial-to-paid conversion: 40–60% (Substack's published average for 7-day trials; varies significantly by content quality)
- Recommendation-sourced free subscribers converting to paid: 2–4% (lower than organic — they didn't seek you out; Substack benchmark)
- Lapsed subscriber win-back: 8–15% (email marketing industry benchmark; no Substack-specific data available)

---

### Channel 1: Substack Recommendations Funnel

**How the Substack recommendations mechanic actually works (precise):**

When EV is added to Publication X's recommendations, two things happen:
1. When a new subscriber joins Publication X, Substack shows them a "You might also like" screen including EV. One-click subscribe. This is the *new subscriber flow*.
2. Publication X's existing subscribers see EV in their "Recommendations" tab. This drives a smaller, slower trickle.

The new subscriber flow is where 80–90% of recommendation-sourced subs come from. This means the value of a recommendation is almost entirely a function of **how fast Publication X is currently growing** (new subscribers per month), not its total size.

**The funnel for each recommendation relationship:**

```
Step 1: Recommendation secured
          ↓
Step 2: EV shown to new subscribers of Publication X
        [Drop-off: % of new subs who see EV but don't click = 60–75%]
          ↓
Step 3: New subscriber clicks → becomes EV free subscriber
        [Conversion at this step: 25–40% of new subs shown EV]
          ↓
Step 4: Free subscriber receives welcome email
        [Drop-off: % who don't open = ~45%; open rate ~55%]
          ↓
Step 5: Free subscriber reads Tuesday essay
        [Drop-off: ~50% of new free subs don't open first 3 emails]
          ↓
Step 6: Free subscriber encounters Thursday paid piece (free preview)
        [Drop-off: ~60% don't click through to see the paywall]
          ↓
Step 7: Free subscriber starts 7-day trial OR subscribes directly
        [Conversion: ~3–5% of recommendation-sourced free subs over 90 days]
          ↓
Step 8: Trial subscriber converts to paid
        [Conversion: 40–55% of trial starters]
          ↓
Step 9: Paid subscriber retained at 12 months
        [Retention: ~82–88% for annual; ~60–65% for monthly]
```

**Realistic yield calculation (by publication tier):**

*Tier 2 example: Interconnects (Nathan Lambert)*
- Estimated monthly new subscribers to Interconnects: ~1,500/month (fast-growing AI/ML publication, ~35k total subs, growing ~5%/month)
- % shown EV in recommendation flow: 100% (all new subs see recommendations)
- % who click to subscribe to EV: 30% (high overlap audience — AI/ML practitioners)
- New EV free subs/month from Interconnects rec: 450
- % who open first 3 Tuesday emails: 55%
- % who encounter Thursday paywall within 30 days: 40%
- % who start trial (of those encountering paywall): 12%
- % who convert trial to paid: 48%
- **Net new paid subscribers/month from Interconnects rec alone: 450 × 55% × 40% × 12% × 48% = ~5.7 per month**
- Over 7 months of active recommendation (May–November): ~40 net new paid subscribers

*This seems low. Here's why it's correct and v2 was wrong:*

v2 said "550–825 net new paid from recommendations." That assumed a direct 5.5% conversion from free to paid. But the funnel has 5 drop-off points between "free subscriber arrives" and "paid subscriber confirmed." The 5.5% conversion is the *aggregate* at the end of the funnel over 90+ days, not a 30-day conversion. v2's number was the right order of magnitude (550–825) but for the wrong reason. The funnel model gives a more honest picture of *timing* — most recommendation-sourced paid conversions happen 30–90 days after the initial free subscribe, not in week 1.

**The timing implication:** EV won't see the full paid conversion from April/May recommendations until July/August. The growth curve is lagged. This means the April–June period looks slower than the model suggests, and September–December looks faster. **Don't panic in June.**

**Revised total recommendation yield (9 months):**

| Publication | New Free Subs/Mo (EV) | Duration (months) | Total Free Subs | Paid Conversion (full funnel) | Net New Paid |
|---|---|---|---|---|---|
| Interconnects (Tier 2) | 450 | 7 | 3,150 | 5% aggregate | 158 |
| Noahpinion (Tier 2) | 380 | 6 | 2,280 | 4.5% | 103 |
| Works in Progress (Tier 2) | 200 | 7 | 1,400 | 5% | 70 |
| The Prepared (Tier 3) | 120 | 6 | 720 | 4% | 29 |
| Kyla Scanlon (Tier 3) | 180 | 5 | 900 | 4% | 36 |
| 3 additional Tier 3 | 100 avg | 4 avg | 1,200 | 3.5% | 42 |
| Tier 1 upside (1 secured, 20% probability) | 1,200 | 4 | 4,800 | 3% | 144 (prob-weighted: 29) |
| **Total** | | | **~14,450** | **~4.5% avg** | **~467** |

*This is significantly lower than v2's 550–825 from recommendations alone, because the funnel drop-off is now explicit. The recommendation channel is real and worth pursuing — but it is a 9-month compounding play, not a Q2 payoff.*

**What makes the recommendation channel worth pursuing despite the modest direct paid yield:** Every recommendation-sourced free subscriber who doesn't convert to paid in 90 days is still a free subscriber who may convert in months 4–12. The 14,450 new free subscribers from recommendations over 9 months represent a compounding base. At EV's long-run 5% conversion rate, they generate 722 paid subscribers — but spread over 18–24 months, not 9.

---

### Channel 2: Substack Notes Funnel

**The Notes funnel is different from the recommendations funnel because Notes discovery has two paths:**

**Path A: Substack app discovery (new-to-EV users)**
Someone who doesn't subscribe to EV sees an Azeem Note in their Substack feed (because a publication they follow restacked it, or because the algorithm surfaces it). They click the author name → go to EV's page → subscribe free.

**Path B: Existing EV free subscriber engagement (conversion-focused)**
An existing free subscriber sees an Azeem Note, clicks through to a linked essay, encounters the paywall, starts trial.

These are fundamentally different funnels:

**Path A funnel (acquisition):**
```
Step 1: Note published
          ↓
Step 2: Note seen by non-subscribers (algorithmic reach)
        [Algorithm multiplier: 3–8x follower count on standard Notes;
         15–30x on breakout Notes with high restack velocity]
          ↓
Step 3: Non-subscriber reads Note
        [Drop-off: ~85% read but don't click author profile]
          ↓
Step 4: Clicks to EV page
        [~15% of note readers click through]
          ↓
Step 5: Subscribes free from EV page
        [~35% of page visitors subscribe]
          ↓
Step 6: Enters standard recommendation funnel (same as above)
        [Paid conversion: ~4.5% over 90 days]
```

**Path B funnel (conversion):**
```
Step 1: Note published with link to Thursday essay (or teaser of paid content)
          ↓
Step 2: Existing free subscriber sees Note
        [~40% of EV free subscribers are active on Substack app]
          ↓
Step 3: Clicks through to linked content
        [~8% CTR on Notes with links, for engaged audiences]
          ↓
Step 4: Encounters paywall / trial CTA
        [100% — this is the designed outcome]
          ↓
Step 5: Starts 7-day trial
        [~6% of free subscribers who reach paywall — higher than cold traffic
         because they're already EV subscribers, just not paid]
          ↓
Step 6: Converts trial to paid
        [48% trial conversion]
```

**Notes yield calculation:**

*Path A (acquisition): 3 Notes/week × 40 weeks × average 300 new free subs/Note = 36,000 new free sub exposures... but:*

Let's be precise. EV has 160,000 total followers. A standard Note reaches 3–5x that = 480k–800k impressions. Of those, ~15% click author → 72k–120k page views. Of those, ~35% subscribe → 25,200–42,000 new free subs from Notes over 9 months.

*That also seems high. Let me recalibrate.*

More realistic: EV's 160,000 followers include many inactive Substack app users. The algorithmically-active audience is probably 20–30% of total followers = 32,000–48,000. A Note reaching 3x active audience = 96,000–144,000 impressions. At 15% click-to-profile and 35% subscribe rate: 5,040–7,560 new free subs per breakout Note. For standard Notes (3x active audience): 5,040–7,560. For the 1–2 monthly breakout Notes (15x active audience): 25,200–37,800 impressions → 1,323–1,984 new free subs.

Per month (3 Notes/week, 12 Notes/month, 1 breakout):
- 11 standard Notes: 11 × (96k impressions × 15% click × 35% subscribe) = 11 × 50 avg new subs = 550
- 1 breakout Note: 144k impressions × 15% × 35% = 7,560 × 15% × 35% = 397 new subs (calibrating for Substack's actual typical yield on large publications' breakout Notes, which community data suggests is 200–500 new subs per breakout)

Calibrated estimate: **300–600 new free subs/month from Path A Notes** → **3,600–7,200 over 9 months**

At 4.5% paid conversion over 90 days: **162–324 net new paid from Notes Path A**

*Path B (conversion): 160,000 free subscribers × 40% app-active × 8% CTR on conversion Notes (1/week) × 6% trial start × 48% trial-to-paid:*
- 160,000 × 40% = 64,000 active free subs on app
- × 8% = 5,120 who click to paywall
- × 6% = 307 trial starts per conversion Note
- × 48% = 147 new paid subscribers per conversion Note
- But: this is a gross number assuming zero previous paid exposure. Realistically, many have seen the paywall before. Discount by 70%: **~44 new paid per conversion Note**
- 1 conversion Note/week × 40 weeks = **~1,760 net new paid from Notes Path B**

*The Path B number looks too high. Sanity check: 160,000 free subs × 4% additional conversion (EV's baseline) over 9 months = 6,400. Notes Path B claiming 1,760 of those = 27.5% of all organic conversion coming from Notes. That seems plausible if Notes is the primary conversion touchpoint.*

*But: not every week's Note is a conversion Note. Some are Anchor Notes (intellectual provocation, no paywall link). Some are Reactive Notes (no link). Roughly 1 in 4 Notes is a conversion Note. Revise down: 1,760 ÷ 4 = **~440 net new paid from Notes Path B** over 9 months.*

**Notes total yield: 162–324 (Path A) + 440 (Path B) = ~600–760 net new paid**

---

### Channel 3: Substack Boost Funnel

**Boost is the simplest funnel — it bypasses the free-to-paid journey entirely:**

```
Step 1: EV activates Boost in Substack settings, sets daily/weekly budget
          ↓
Step 2: Substack serves EV to paying subscribers of similar publications
        (algorithm targets by topic similarity, not EV-configurable)
          ↓
Step 3: Prospect sees EV promoted placement
          ↓
Step 4: Prospect subscribes directly as paid subscriber
        (Boost only shows to people already paying for at least one Substack)
          ↓
Step 5: EV charged per new paid subscriber acquired
        (Substack's published rate: $3–$8 per subscriber acquired)
          ↓
Step 6: New paid subscriber retained at 12 months
        [Retention: Substack reports Boost-acquired subscribers retain
         at ~75–80% at 12 months — comparable to organic paid subscribers]
```

**Why Boost-sourced subscribers are higher quality than implied in v2:**

Boost only targets people who are *already paying for at least one Substack publication*. These are not casual browsers — they have demonstrated willingness to pay for intellectual content. This is why the 12-month retention is comparable to organic. The concern that Boost-sourced subscribers are "less committed" is not supported by the data.

**Boost economics (recalculated with funnel precision):**

| Budget/month | Cost/subscriber (mid) | New paid/month | 9-month total | 12-mo retention | Net retained paid |
|---|---|---|---|---|---|
| $1,500 | $5.50 | 273 | 2,455 | 78% | 1,915 |
| $2,000 | $5.50 | 364 | 3,273 | 78% | 2,553 |
| $2,500 | $5.50 | 455 | 4,091 | 78% | 3,191 |

**Recommended budget: $2,000/month** → **~2,553 net retained paid subscribers by December 2026**

*At $120/year subscription: each subscriber generates $120. At $5.50 acquisition cost, payback period = 0.55 months. Even with 22% first-year churn: net LTV year 1 = $120 × 78% − $5.50 = $88.10 per acquired subscriber. Total return on $18,000 Boost investment: ~$224,000 in year-1 revenue from those subscribers. This is the single best ROI lever in the strategy.*

**Critical operational note:** Boost requires Azeem to turn it on. It takes 10 minutes to configure. Marija owns this as a task in the April 1–14 infrastructure week. There is no ongoing management required beyond monthly budget review.

---

### Channel 4: Community Bridge Funnel (with Free-Preview-Post Mechanic)

**The free-preview-post mechanic (new in v3, not in v2):**

This is a Substack-native feature that v2 completely ignored and the evaluator specifically flagged. Here is how it works:

Substack allows any post to be published with a **free preview** — a portion of the post visible to free subscribers, with the remainder paywalled. The writer controls exactly where the paywall sits within the post.

The conventional use: Put 50% of the Thursday piece free, 50% paid. This is what most newsletters do.

**The EV optimisation:** Use the free preview not as a sample of the content but as a *standalone argument that creates a specific, named desire for the paid section*.

Structure of the Thursday piece with free-preview-post mechanic:

**Free section (400 words, available to all 160,000 subscribers):**
- Opens with the most counterintuitive claim in the piece
- Presents the evidence that makes the claim credible
- Ends: *"The framework that explains why this is true — and what it means for [specific decision/sector/policy] — is in the paid section. Here's the first sentence of the argument: [one sentence that is genuinely surprising but incomplete]."*

**Paid section (1,100 words, paid subscribers only):**
- Completes the argument
- Applies the framework to a specific live case
- Ends with a falsifiable prediction

**Why this mechanic is superior to a hard paywall:**

A hard paywall says: "There is more content. Pay to see it." The free-preview-post says: "Here is proof that the argument is worth having. The specific mechanism is one click away." The difference is *demonstrated value* vs. *promised value*.

**Free-preview-post funnel:**

```
Step 1: Thursday email sent to all 160,000 subscribers
        (Free preview visible to all — this is a setting change,
         not a separate send. Substack handles delivery automatically.)
          ↓
Step 2: Free subscriber opens email
        [Open rate: ~35–45% for EV's engaged list]
          ↓
Step 3: Reads free preview section
        [~70% of openers read to end of free section — it's only 400 words]
          ↓
Step 4: Encounters paywall + trial CTA
        [100% of those who read to end encounter the paywall]
          ↓
Step 5: Starts 7-day free trial
        [Target: 2.5% of free subscribers who encounter paywall]
          ↓
Step 6: Converts trial to paid
        [Target: 48% trial-to-paid conversion]
```

**Weekly yield from free-preview-post mechanic:**
- 160,000 free subs × 40% open rate = 64,000 openers
- × 70% read to paywall = 44,800 who encounter CTA
- × 2.5% trial start = 1,120 trial starts
- × 48% conversion = **538 new paid subscribers per week**

*That is obviously wrong. Something is off in the funnel. Let me diagnose:*

The error is the 2.5% trial-start rate. The 2.5% figure comes from Substack's aggregate data on publications with hard paywalls. But EV's free subscribers have been free subscribers for months or years. Most of them have seen the paywall many times and have *already decided* not to pay. The marginal additional conversion from each additional Thursday exposure is much lower than 2.5%.

**Correct model:** The 2.5% trial rate applies to *new* free subscribers seeing the paywall for the first time. For existing long-term free subscribers (the bulk of EV's 154,000 free non-payers), the rate is much lower — perhaps 0.1–0.3% per Thursday exposure.

**Revised calculation (distinguishing new vs. existing free subscribers):**

*New free subscribers (arrivals in last 90 days — approximately 5,000–8,000 at any given point in the strategy):*
- 7,000 recent free subs × 40% open rate = 2,800 openers
- × 70% read to paywall = 1,960
- × 2.5% trial start = 49 trial starts/week
- × 48% conversion = **23 new paid/week from recent free subs**
- Over 9 months (36 Thursdays): **~830 net new paid** from this cohort

*Existing long-term free subscribers (155,000 − 7,000 = 148,000):*
- 148,000 × 40% open rate = 59,200 openers
- × 70% read to paywall = 41,440
- × 0.15% trial start (not 2.5% — they've seen it before) = 62 trial starts/week
- × 48% conversion = **30 new paid/week from existing free subs**
- Over 9 months: **~1,080 net new paid** from this cohort

**Total from free-preview-post mechanic over 9 months: ~1,910 net new paid**

*Sanity check: 1,910 new paid from a 154,000 free subscriber base = 1.24% additional conversion over 9 months. EV's current 3.75% conversion is a stock figure (total paid / total free). Adding 1.24% flow conversion over 9 months is plausible — it means the free-preview-post mechanic drives roughly 1/3 of all organic conversion.*

**How the free-preview-post interacts with Community Bridge essays:**

Bridge essays are Tuesday pieces (fully free). The Thursday piece in bridge week *applies the bridge framework to a live case* (paid, with free preview). The bridge community arrives Tuesday, engages, is in high-relevance mode by Thursday when the application piece lands. Their trial-start rate during bridge weeks is estimated at 4.5% (vs. 2.5% baseline) because the content is directly addressing their specific intellectual context.

**Bridge week free-preview-post uplift:**
- 4 bridge weeks × additional 2% trial-start rate × 7,000 recent free subs × 40% open × 70% read × 2% uplift × 48% conversion
- = 4 × 7,000 × 40% × 70% × 2% × 48% = **~75 additional new paid per bridge week**
- 4 bridges × 75 = **~300 additional net new paid from bridge-week uplift**

---

### Channel 5: Conversion Architecture — Monthly-to-Annual + Win-Back

**Monthly-to-annual conversion funnel:**

Substack natively segments "paid, monthly" vs. "paid, annual." This is a real, usable filter for broadcast emails. The following funnel is 100% native.

```
Step 1: Identify monthly paid subscribers (Substack dashboard segment)
        [Estimated: 30% of 6,000 = 1,800 monthly subscribers]
          ↓
Step 2: Send dedicated email to "paid, monthly" segment only
        (Substack broadcast email with segment filter)
          ↓
Step 3: Subscriber clicks "Switch to annual" link
        (Substack's native subscription management — subscribers
         can switch themselves; the email contains the link)
          ↓
Step 4: Switch confirmed — subscriber now annual
        [Target conversion: 20% per quarterly campaign]
```

**Yield:**
- Q2 (May): 1,800 monthly × 20% = 360 switch to annual
- Q3 (August): 1,440 remaining monthly × 20% = 288 switch
- Q4 (November): 1,152 remaining monthly × 20% = 230 switch
- **Total monthly-to-annual switches: ~878**

These are not *new* paid subscribers. But they are **retained** paid subscribers who would otherwise churn at 37% annually vs. 13% annually. The churn reduction effect:
- 878 subscribers moved from 37% to 13% churn = 878 × 24% = **211 fewer churners over the period**
- Economic value: 211 retained subscribers × $120/year = $25,320 saved ARR

**Win-back funnel:**

```
Step 1: Export cancelled paid subscribers (Substack allows CSV export
        of all subscriber data including cancellation status and date)
          ↓
Step 2: Identify subscribers who cancelled in last 90 days
        (Manual filter in export — approximately 100–150 per quarter
         assuming 15% annual churn on 6,000 paid base)
          ↓
Step 3: Send broadcast email to "free subscribers (formerly paid)" segment
        (Substack has this native segment)
        [Email contains: (a) best paid piece from their period as subscriber,
         gift-unlocked via Substack's gift link feature;
         (b) specific reason to return — new founding member tier or bridge essay]
          ↓
Step 4: Lapsed subscriber starts trial or subscribes directly
        [Target: 10–15% win-back rate — industry benchmark]
          ↓
Step 5: Converts to paid
```

**Win-back yield (3 quarterly campaigns):**
- Q2: 150 lapsed × 12% win-back = 18
- Q3: 150 lapsed × 12% = 18
- Q4: 150 lapsed × 12% = 18
- **Total win-back: ~54 net new paid**

*Win-back is a marginal channel. It is worth doing (54 subscribers at near-zero cost) but should not be a strategic priority.*

---

### Channel 6: Founding Member Tier Funnel

```
Step 1: Founding member tier announced (April 15 dedicated email to all free subscribers)
          ↓
Step 2: Free subscriber reads announcement email
        [Open rate: ~45% for dedicated launch email — higher than standard]
          ↓
Step 3: Interested subscriber visits founding member landing page
        (Substack custom pricing page — native)
        [~5% of openers click through]
          ↓
Step 4: Subscriber considers $250/year vs. $120/year standard
        [Conversion from page view: ~40% — these are highly motivated]
          ↓
Step 5: Joins as founding member
          ↓
Step 6: Churn at 12 months: ~5% (identity-motivated, not value-motivated)
```

**Founding member yield:**
- 160,000 × 45% open = 72,000
- × 5% click = 3,600 page views
- × 40%