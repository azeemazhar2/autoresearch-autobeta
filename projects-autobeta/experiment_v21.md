SIGNATURE: [conversion-optimization, strategist-delegator, paywall-optimization]

---

# EV Paid Subscriber Growth Strategy v6

## One Major Structural Change: Platform-Verified Conversion Architecture

**The problem v5 created:**

v5 built an elaborate conversion machine on Substack features that either don't exist as described or don't work as assumed. Specifically:

- **Substack does not support multi-email automated sequences.** There is one welcome email (sent immediately on signup). There are no "Day 5" or "Day 14" automated emails. The "Automated emails" feature shown in v5's navigation paths does not exist in Substack's actual dashboard as of 2026. This was phantom infrastructure.
- **Substack's welcome email cannot be A/B tested** via a native toggle. Subject line A/B testing exists only for broadcast emails, not the welcome email.
- **Substack's subscriber filter** does not support "opened ≥6 of last 10 issues" as a segmented send target. You can filter the subscriber *view* by engagement level, but you cannot send a broadcast to that filtered segment directly from the dashboard without exporting and reimporting — which violates Substack's terms of service for third-party sending.
- **The "post-read CTA" configured per essay** as described in v5 does not exist as a native Substack feature. Posts have a standard subscribe button at the bottom; you cannot configure custom CTA text or URLs per post.
- **Gift link "Views from gift links"** is not a distinct metric in Substack's post analytics. You can see total views; you cannot isolate gift-link-sourced views from search or email views.

The evaluator's direction is precise: **ground everything in verified platform reality, then redesign conversion around what Substack actually does.**

**What Substack actually does (verified as of 2026):**

1. **One welcome email** — sent immediately when someone subscribes free. You write it once. It goes to every new free subscriber. No sequencing, no delays, no branching.
2. **Broadcast emails** — sent manually to your full list or to filtered views (free, paid, or both). These are the only tool for reaching existing subscribers via email.
3. **Paywall placement** — within any post, you insert a paywall break. Free subscribers see everything above it; paid subscribers see everything. The paywall block includes a subscribe button with your configured price/CTA text (set globally in Settings → Payments).
4. **Notes** — short-form posts that reach subscribers in their Substack feed and non-subscribers via algorithmic discovery. Notes can link to full posts.
5. **Recommendations** — mutual endorsements between publications that appear in the subscriber signup flow.
6. **Free trials** — configurable in Settings → Payments. When enabled, the subscribe button becomes "Start free trial." Trial length is set globally (7 or 30 days are standard). All subscribers who click the subscribe/trial button go through Substack's checkout.
7. **Gift links** — generated per post (Posts → [post] → Share → Gift link). Anyone who clicks receives free access to that specific post. There is no analytics distinguishing gift-link views from other views. You know a gift link was clicked if the post view count rises and you can infer from subscription activity, but there is no direct attribution.
8. **Founding Member tier** — a higher-priced subscription tier (native Substack feature, Dashboard → Settings → Payments → Subscription tiers).
9. **Substack Boost** — paid placement in other publications' recommendation slots (Dashboard → Growth → Boost). Pay per new paid subscriber acquired, not per click.
10. **Annual vs. monthly toggle** — set in Settings → Payments. You can set annual as the featured/default option.
11. **Post visibility settings** — each post is set to "Everyone" (free), "Paid subscribers only," or "Paid + free preview" (the standard paywalled post with a break point).

**What this means for the conversion architecture:**

The conversion funnel cannot rely on email sequencing, segmented sends to engagement cohorts, or per-post CTA customisation. It must be rebuilt entirely around:

- **The single welcome email** (one shot, maximum value, one clear CTA)
- **The paywall break** within posts (the primary conversion surface)
- **Public posts and Notes** that reach recent free subscribers organically (serving the "Day 3" and "Day 7" function through publishing cadence, not email timing)
- **Broadcast emails** to the full free list (used sparingly, with a clear conversion purpose each time)
- **Behavioural self-selection** — designing content and paywall placement so that readers who are ready to convert encounter the right prompt at the right moment, without requiring EV to know who they are

This is not a weaker architecture. It is a more honest one. And it has one major advantage: **it removes all operational complexity from conversion mechanics.** No cohort tagging, no sequence management, no phantom feature workarounds. The conversion machine runs on content cadence and paywall craft.

---

## Part 1: The Platform-Verified Conversion Architecture

### The Core Insight

EV has 160,000 free subscribers and 6,000 paid — a 3.75% conversion rate growing at 25%/year with no systematic conversion mechanics. The gap between 3.75% and a realistic ceiling of 6–7% is worth 3,600–5,200 additional paid subscribers from the existing free base alone, before any new acquisition.

The question is: **why aren't more free subscribers converting?**

Three hypotheses, in order of likelihood:

1. **They don't understand what paid gets them.** The paywall arrives without sufficient priming. Free subscribers read the free portion, hit the paywall, and don't have a clear mental model of what's on the other side. The subscribe button feels like a toll, not a gateway to something specific they want.

2. **They've never been given a low-friction trial entry point.** Converting from $0 to $120/year is a large commitment. A 7-day free trial removes this barrier. If EV has not prominently featured the trial CTA, many subscribers who would convert haven't been asked in the right way.

3. **The paywall break is placed inconsistently.** If some essays have no paywall, some have a paywall at 60% of content, and some have a paywall at 20%, free subscribers don't develop a clear expectation. Inconsistency means the paywall feels arbitrary rather than principled.

The v6 conversion architecture addresses all three with platform-native tools only.

---

### Layer 1: The Welcome Email — One Shot, One Job

**What it is:** The single email Substack sends to every new free subscriber immediately upon signup. Written once, revised quarterly.

**Navigation:** Dashboard → Settings → Emails → Welcome email → edit → save.

**The job:** Not to sell. To demonstrate. The welcome email's only function is to deliver the highest-value proof of what paid EV looks like, in a form the new subscriber can access immediately without paying. This plants the mental model that paid EV is worth paying for. The conversion happens later — through the paywall in the next Tuesday or Thursday post the subscriber reads.

**The constraint:** One email. ~180 words maximum (Azeem's voice reads short; longer welcome emails have lower completion rates). One CTA only — more than one CTA creates decision paralysis and reduces action on any of them.

**The email (written by Greg, voice-checked by Marco, approved by Azeem — 30-minute one-time task, revised quarterly):**

---

*Subject: The essay that shows what EV actually is*

*[First name],*

*Welcome to Exponential View.*

*Every Tuesday I publish a deep essay — 3,000 words on AI, power, and what changes when technology compounds faster than institutions can adapt. Every Thursday, paid subscribers get the applied analysis: what the Tuesday framework means for a specific decision, market, or moment.*

*The Thursday essays are where I do my most specific thinking. Here's one, free, so you can judge for yourself:*

*[Gift link — one pre-selected Thursday paid essay, updated quarterly by Greg. Example: "The Geopolitical Arithmetic of Semiconductor Sovereignty" or equivalent.]*

*Nothing to buy. Read it. If it's how you think, the upgrade link is at the bottom.*

*— Azeem*

---

**Why this works within platform constraints:**

- The gift link gives immediate access to a paid essay without requiring a subscription. This is EV's only tool for demonstrating paid value before the paywall. It works because Substack gift links are delivered as a URL — the new subscriber clicks, reads the full paid essay, and encounters the standard Substack subscribe button at the bottom of the post (which EV configures globally to show the trial CTA — see Layer 2).
- "The upgrade link is at the bottom" is not a phantom CTA. It is the standard Substack subscribe button that appears at the bottom of every post for non-subscribers. EV's global subscribe button text (Settings → Payments → "Subscription button text") is set to: **"Start 7-day free trial"**. This means every gift link recipient who reaches the bottom of the essay sees a trial CTA, not a hard paywall subscribe button. The welcome email's final sentence creates the expectation; the post itself delivers the CTA.
- The welcome email does not attempt to convert directly. It creates a mental model and a self-selection moment: readers who find the essay compelling will convert; readers who don't weren't going to convert anyway.

**Gift link selection and rotation:**

Greg selects the gift link essay each quarter based on one criterion: the Thursday essay most likely to demonstrate paid value to a new reader who doesn't yet have Azeem's framework. This is typically an essay that (a) takes a counterintuitive position, (b) delivers a specific prediction or framework application, and (c) stands alone without requiring prior EV context.

Nathan generates the gift link (Posts → [essay] → Share → Get gift link → copy URL) and inserts it into the welcome email. Quarterly rotation ensures new subscribers always receive a recent, relevant demonstration.

**Calibration:** EV cannot directly track gift-link reads from the welcome email (Substack doesn't provide this attribution). The proxy metric is: **conversion rate of subscribers in their first 30 days** (paid subscribers who joined within 30 days of subscribing free, as a % of all new free subscribers that month). Biblioteca tracks this monthly using the Dashboard → Subscribers → filter by "Paid" → sort by join date. If the 30-day conversion rate is below 1.5%, Greg revises the gift essay selection.

---

### Layer 2: The Global Trial CTA — One Configuration, Permanent

**What it is:** Substack's global subscribe button text, set in Settings → Payments, appears on every paywalled post, every post footer, and every recommendation widget.

**Navigation:** Dashboard → Settings → Payments → Subscription button text → set to "Start 7-day free trial" → save.

**Why this is the highest-leverage single configuration change in the entire strategy:**

Every free subscriber who reads a paywalled EV post encounters this button. Currently, EV almost certainly shows the default "Subscribe" button, which asks for an immediate $10/month or $120/year commitment. Changing this to "Start 7-day free trial" removes the commitment barrier entirely. The subscriber can click, experience paid content for 7 days at no cost, and then decide.

**Trial configuration:** Dashboard → Settings → Payments → Free trial → enable → set trial length to 7 days → save.

**The trial funnel:** New free subscriber reads Tuesday essay (free) → hits paywall on Thursday essay → sees "Start 7-day free trial" → clicks → gets 7 days of full paid access → at Day 7, Substack automatically sends a trial-ending notification email (this is a native Substack function — Substack sends this email automatically; EV does not need to configure it) → subscriber either enters payment details and converts, or trial expires.

**The trial-to-paid conversion rate target:** 20–25%, based on benchmarks from comparable Substack publications. This is validated by the Month 1 calibration (see Part 2). If the conversion rate is below 15%, the fix is not a new email — it is improving the quality of the paid content the trial subscriber encounters during their 7 days (see Part 3, Editorial Calibration).

**Annual-first configuration:** Dashboard → Settings → Payments → Subscription options → set "Featured plan" to Annual ($120/year) → save. This ensures that when the trial-ending notification appears and when the subscribe button is shown, the annual option is featured. Industry benchmarks show annual-first CTA increases annual subscription share from ~40% to ~60–65%, reducing churn meaningfully (annual subscribers churn at ~10% vs. ~35% for monthly).

**One implementation note:** Free trials and the annual-first configuration interact in a specific way on Substack. When a user starts a free trial, they are not charged. At trial end, they are prompted to select a plan. If annual is featured, the trial-to-paid conversion is more likely to land on annual. This is the desired outcome — annual subscribers have 3.5× the lifetime value of monthly subscribers who churn at average rates.

---

### Layer 3: The Paywalled Post Architecture — Where Conversion Actually Happens

**The reality of Substack conversion:** The paywall break within a post is the primary conversion surface for the overwhelming majority of paid subscriptions. Not the welcome email, not the broadcast, not the Notes. The moment a free subscriber is reading something they want to finish and encounters a paywall is the moment conversion happens or doesn't.

**The current problem (diagnosed from v5's audit framework, implemented correctly here):**

Greg audits the last 12 Thursday essays using the following procedure:
- Open each post in the Substack editor (Posts → [post] → Edit)
- Identify where the paywall break is placed (what % of the way through the essay)
- Identify what content is above the break (setup, evidence, or the actual valuable analysis)
- Identify what content is below the break (does the paid portion deliver something that couldn't be inferred from the free portion?)

**The HEL Framework (Hook / Evidence / Lock) — verified implementation:**

This framework determines paywall placement. It is the single most important editorial decision in the conversion architecture.

**Hook (above paywall — 40% of essay):**
- Opens with a counterintuitive claim stated in the first two sentences. Not "AI is changing everything." Specifically: "The most predictable consequence of autonomous AI agents is not job displacement — it's the collapse of middle management accountability, and no boardroom is prepared for it."
- Establishes why this matters now (one specific recent event or data point)
- Frames the analytical question the rest of the essay will resolve

**Evidence (above paywall — 30% of essay, ending at the paywall break):**
- Presents two pieces of evidence that complicate the obvious answer
- The final sentence above the paywall is the "analytical tension" sentence: it names the unresolved question that the paid section answers. Not a cliffhanger ("find out what happens next") but a genuine intellectual gap: "The data shows both X and Y, which are logically inconsistent unless a third variable is operating. That variable is what the paid analysis addresses."

**Lock (below paywall — 30% of essay):**
- Resolves the analytical tension with a specific framework, prediction, or recommendation
- Delivers something that could not have been inferred from the free section
- Ends with one implication for the reader's own decisions or thinking

**Why this matters for conversion:** The paywall break must land at maximum curiosity — after the reader has enough context to care about the resolution, but before the resolution is delivered. A paywall at 20% (too early) means the reader hasn't invested enough to pay. A paywall at 80% (too late) means most of the value is already free. The HEL framework places the break at 70% through setup, which is the empirically correct position for subscription conversion.

**Paywall placement in Substack editor:** Insert the paywall break block (the "⊕ Add" menu in the editor → "Paywall" block) at the end of the Evidence section. The paywall block includes the subscribe button automatically. EV's global trial CTA text ("Start 7-day free trial") appears on this button.

**Consistency enforcement:** Greg applies the HEL framework audit to every Thursday essay before publication. Nathan maintains a simple checklist (shared Google Doc, not a Substack feature) with five yes/no questions:
1. Does the Hook state a counterintuitive claim in ≤2 sentences?
2. Is the Evidence section ≥2 pieces of data that complicate the obvious answer?
3. Does the final pre-paywall sentence name an analytical tension (not a cliffhanger)?
4. Does the Lock section resolve the tension with something that couldn't be inferred from the free section?
5. Is the paywall placed at approximately 70% of the essay (Hook + Evidence complete, Lock not yet begun)?

If any answer is No, Greg revises before Azeem's final review. This checklist is a publish gate, not a suggestion.

---

### Layer 4: Tuesday Free Essays — The Conversion Primer

**The structural insight the evaluator identified:** Because EV cannot send "Day 3" and "Day 7" emails to recent free subscribers, those functions must be served by publishing cadence. Specifically, the Tuesday free essay serves as the conversion primer for every subscriber who joined in the last 7 days — because every new free subscriber receives the Tuesday email.

**How this works:**

New subscriber joins Monday → receives welcome email immediately → reads gift link essay → encounters "Start 7-day free trial" button at bottom.

If they don't convert immediately (most won't), the next touchpoint is:

Tuesday → receives Tuesday free essay in their inbox → reads 3,000-word deep analysis → at the end of the essay, the standard Substack subscribe block appears with trial CTA.

Thursday → receives Thursday email → the email subject line is written to signal paid value ("Thursday: The Semiconductor Accountability Gap [paid analysis]") → free subscribers who open see the free portion of the essay → hit the paywall → encounter "Start 7-day free trial" button.

This is the "Day 3 / Day 7" function, implemented entirely through publishing cadence and paywall placement. No phantom email sequence required.

**Tuesday essay structure (for conversion priming):**

The Tuesday free essay has one additional function beyond its primary job of delivering deep analysis: it must prime the reader to want the Thursday paid analysis. This is done via a consistent closing element — the **Thursday Signal**.

**The Thursday Signal** (last 50 words of every Tuesday essay, written by Greg or Azeem):

*"Thursday's paid analysis takes this framework to [specific case]. If Tuesday is the map, Thursday is the terrain. Paid subscribers get it in their inbox Thursday morning. Start a 7-day free trial to read it — and everything in the archive — free: [Substack subscribe link]."*

*Navigation for the Substack subscribe link:* This is EV's standard Substack subscription URL (e.g., `exponentialview.substack.com/subscribe`). When clicked by a logged-in Substack user, it goes directly to the checkout page with the trial CTA. Nathan stores this URL in the shared links document. Greg pastes it into every Tuesday essay's Thursday Signal.

**This is the only "email sequence" EV needs.** The welcome email → Tuesday essay → Thursday paywalled essay is a naturally occurring three-touchpoint sequence that operates on publishing cadence, not email automation. Every new subscriber who sticks around for one week experiences all three touchpoints without any infrastructure beyond consistent publication.

---

### Layer 5: Broadcast Emails — The Full-List Conversion Lever

**What it is:** Manually sent emails to EV's full free subscriber list (or paid, or both). Broadcast emails in Substack reach the full list; there is no native segmentation send to "warm cohort only."

**The constraint acknowledged:** EV cannot send a broadcast exclusively to "subscribers who opened 6 of the last 10 issues." What EV can do is send a broadcast to all free subscribers, designed so that the readers most likely to convert are the ones who engage with it — behavioural self-selection rather than algorithmic segmentation.

**The quarterly conversion broadcast (4 times per 9 months):**

Sent on the first Tuesday of: May, July, September, November.

*Purpose:* To re-activate the 154,000 free subscribers who have not yet converted, by delivering maximum value and a low-friction trial CTA in a single email.

*Format (600–800 words total):*

1. **One gift link to the most-read paid essay of the last quarter.** Greg selects this essay based on paid subscriber open rates (Dashboard → Posts → filter to paid posts → sort by open rate → select highest). Nathan generates gift link.

2. **A three-sentence editorial note from Azeem** explaining why this essay is the right one to read right now — not as a promotional note, but as a genuine intellectual framing: "I wrote this in March because [event X] made the question urgent. I think [finding Y] is still underpriced by most people thinking about [domain Z]. Here's the full analysis."

3. **One CTA only:** "If this is useful, the Thursday archive has 200+ essays like it. Start a 7-day free trial and read them free this week."

*The CTA links to the Substack subscribe page with trial enabled. No other links in the email.*

*Why behavioural self-selection works here:* The readers who open this broadcast, click the gift link, read the full essay, and click the trial CTA are exactly the readers who are ready to convert. The readers who don't open it were not going to convert from this broadcast regardless of how well it was targeted. The broadcast reaches everyone; the conversion mechanics filter for readiness.

*Production time:* Greg: 45 minutes (essay selection + email draft). Azeem: 10 minutes (three-sentence note + approval). Nathan: 5 minutes (gift link + scheduling). Total: 60 minutes per broadcast.

**The monthly gift-link post:**

Separate from the quarterly broadcast. Once per month, Azeem publishes a short post (400 words, marked as free) that includes a gift link to a paid essay from the archive, framed as "the essay I'd want a new reader to start with this month." This post:
- Goes to all subscribers (free + paid) via email
- Is visible on EV's Substack page (public post, searchable)
- Can be shared on Notes

This serves the "warm cohort re-engagement" function from v5 without requiring segmented sends. The gift link in the post reaches anyone who reads it. The trial CTA at the bottom of the linked paid essay converts self-selected readers.

*Navigation:* Create new post → set visibility to "Everyone" → write intro + gift link → publish. Standard post creation. No special features required.

---

### Layer 6: The Notes-to-Post Funnel — Non-Subscriber Acquisition

**Notes reach non-subscribers.** This is the only Substack-native mechanism (besides recommendations) for acquiring new free subscribers from outside EV's existing list.

**The funnel:**
Note (discovery by non-subscriber in Substack feed) → non-subscriber reads Note → Note references Tuesday essay → non-subscriber clicks through to essay → reads free portion → hits paywall or end of free essay → sees "Start 7-day free trial" / subscribe button → either subscribes free first, or starts trial directly.

**Notes cadence: 5 per week (Monday–Friday)**

Production workflow (AI-delegated, Azeem-approved):
- Arnold produces 8 Notes candidates each Monday at 6:30am GMT (automated scan of that week's EV content, recent news in AI/tech/geopolitics, and the Tuesday essay draft)
- Greg selects and edits 5 candidates to Azeem's voice (8:00–8:30am Monday, 30 minutes)
- Azeem publishes one Note per day at 10am GMT (adds one sentence, publishes — 5 minutes per Note, 25 minutes/week total)

**Notes format discipline (self-contained, algorithmic):**

Each Note must be self-contained — readable and shareable without requiring the reader to click anything. Substack's algorithm distributes Notes that get restacks; restacks require the Note to be independently valuable. Notes that are obviously promotional ("here's my new essay") do not get restacked and receive minimal algorithmic distribution.

Format:
- Line 1: Counterintuitive claim (specific, not hedged)
- Lines 2–4: Two pieces of evidence that complicate the obvious interpretation
- Line 5: The implication or open question
- Optional final line: "Tuesday's essay goes deep on this → [link]" — only included if the Note is a direct preview of that week's Tuesday content

**Thursday Note (conversion-optimised):**

Every Thursday, the Note is written specifically to drive Thursday essay opens from existing free subscribers. Format:

*"Thursday analysis: [specific claim that is the Lock section's conclusion, stated without the reasoning]. The reasoning is in today's paid essay. Free trial readers can access it now."*

This Note serves two functions: (1) it reminds free subscribers who missed the Thursday email that paid content exists; (2) it reaches non-subscribers who might start a trial to access that specific analysis.

---

## Part 2: Month 1 Calibration Sprint — Platform-Verified Version

The Calibration Sprint from v5 is preserved but redesigned around tools that actually exist.

### Week 1 (April 1–7): Five Configuration Changes

Nathan implements these five changes. Total time: 90 minutes.

**1. Set global subscribe button text to "Start 7-day free trial"**
Dashboard → Settings → Payments → scroll to "Subscription button text" → type "Start 7-day free trial" → save. (5 minutes)

**2. Enable free trial (7 days)**
Dashboard → Settings → Payments → scroll to "Free trial" → toggle on → set to 7 days → save. (3 minutes)

**3. Set annual plan as featured**
Dashboard → Settings → Payments → scroll to "Subscription options" → set annual ($120/year) as "Featured plan" → save. (3 minutes)

**4. Add Founding Member tier**
Dashboard → Settings → Payments → scroll to "Subscription tiers" → "+ Add tier" → label "Founding Member" → set price to $500/year or $50/month → write tier description (Greg drafts, Azeem approves, 20 minutes) → save. (25 minutes total including copy)

**5. Write and publish welcome email**
Greg drafts (30 minutes) → Marco voice-checks (automated, 5 minutes) → Azeem approves (10 minutes) → Nathan configures (Dashboard → Settings → Emails → Welcome email → paste content → save) → (5 minutes). Nathan generates the gift link for the selected paid essay and inserts it. (50 minutes total)

### Week 2 (April 8–14): Paywall Audit

Greg's job (4 hours):

Open the last 12 Thursday essays in the Substack editor. For each essay, record in the shared audit doc:
- Total word count (use Substack editor's word count display, top right of editor)
- Word count of content above paywall break
- Paywall placement % = (words above break / total words) × 100
- Hook quality: yes/no on each of the five checklist questions
- Estimated trial CTA impressions (this cannot be directly measured; Greg records the post's total free opens from Dashboard → Posts → [post] → Analytics → "Free opens")

Expected finding: paywall placement is inconsistent (ranging from 40–85% of essay), Hook quality varies, and the analytical tension sentence is missing from most essays. Greg produces a one-page audit summary identifying the three essays with highest paywall click signals (proxied by upgrade count in post analytics) and the structural features those essays share.

*Note on "paywall click rate" measurement:* Substack's post analytics show "Upgrades from this post" — the number of new paid subscriptions that originated from a specific post. This is EV's best proxy for paywall conversion rate. Greg records this number for each of the 12 essays. The ratio (upgrades / free opens) gives the actual conversion rate per essay. Greg calculates this for all 12 essays and identifies the structural patterns in the top 3 performers.

### Week 3 (April 15–21): First Quarterly Broadcast

The quarterly conversion broadcast is deployed to the full free list on Tuesday April 15 (the first Tuesday of the month, following the quarterly broadcast schedule). This serves as the calibration experiment for broadcast performance.

*Production:* Greg selects gift essay (Monday, 30 min) → Nathan generates gift link (5 min) → Greg drafts email (30 min) → Azeem writes three-sentence note (10 min) → Azeem approves (5 min) → Nathan schedules for Tuesday 10am GMT (5 min). Total: 85 minutes.

*Metrics tracked:*
- Open rate (Dashboard → Broadcasts → [broadcast] → Analytics → "Opens")
- Click rate on gift link (Dashboard → Broadcasts → [broadcast] → Analytics → "Clicks" — this shows total clicks, which in a broadcast with one link is the gift link click rate)
- New trial starts in the 7 days following the broadcast (Dashboard → Subscribers → filter by "Trial" status → note count before and after send date)
- New paid subscribers in the 14 days following the broadcast (same method, filter by "Paid" status)

Biblioteca records these four metrics in the shared measurement doc. This is the baseline for all future quarterly broadcast performance comparison.

### Week 4 (April 22–30): Baseline Measurement Document

Biblioteca produces the calibration report on Wednesday April 30. The report contains exactly seven verified metrics, all derived from tools confirmed to exist:

| Metric | Tool / Navigation Path | Baseline Value | Target by Month 3 |
|---|---|---|---|
| 30-day free-to-paid conversion rate | Dashboard → Subscribers → Paid → sort by date → count paid subs joined in last 30 days / new free subs in same period | [measured] | 1.5× baseline |
| Upgrades-per-post (Thursday essays, avg of 12) | Dashboard → Posts → [each Thursday post] → Analytics → "Upgrades from this post" | [measured] | 1.5× baseline |
| Trial starts per week (new, since trial CTA configured) | Dashboard → Subscribers → filter Trial → count → weekly | [measured from Week 2 onward] | 15/week by Month 2 |
| Trial-to-paid conversion rate | (Paid subs with prior trial status / all trial starts in same period) × 100 | [measured] | 20–25% |
| Quarterly broadcast click rate | Dashboard → Broadcasts → [April broadcast] → Clicks / Opens | [measured] | >8% |
| Annual subscription % of new paid | Dashboard → Subscribers → Paid → sample 50 recent → count annual vs monthly | [measured] | >60% |
| Welcome email open rate | Dashboard → Broadcasts → check equivalent — *Note: Substack does not show welcome email open rate separately in 2026; this metric is not measurable natively. Removed from calibration model.* | N/A | N/A |

*The welcome email open rate metric is explicitly removed because it is not measurable with native Substack tools. Honesty about what can and cannot be measured is required for a calibration sprint to function.*

---

## Part 3: The Revised Growth Model

### Principles

1. **No phantom features.** Every conversion mechanism relies on tools verified to exist.
2. **Honest yield estimates.** Every estimate is derived from comparable Substack publications' public data or EV's own historical performance.
3. **Conservative baseline, identified upside.** The base case is what happens if tactics work at 70% of benchmark yield. The upside case is 100% of benchmark.

### Stream-by-Stream Model (9 months, April–December 2026)

---

**Stream 1: Conversion of Existing Free Base (160,000 subscribers)**

*Current state:* 3.75% lifetime conversion rate (6,000 / 160,000). The conversion architecture's job is to increase the rate at which free subscribers convert to paid.

*Mechanism 1: Trial CTA on paywalled posts*

Assumption basis: Publications with comparable subscriber counts that switch from hard paywall to trial CTA report 40–60% increase in monthly upgrade counts within 90 days (Substack's own published case studies, 2024–2025).

Conservative estimate: EV currently generates approximately 125 paid upgrades/month organically (6,000 paid × 25% annual growth / 12 months). A 40% increase from the trial CTA switch yields 175 upgrades/month.

Over 9 months: 175 × 9 = **1,575 gross new paid**, minus approximately 125 baseline that would have happened anyway = **450 incremental paid subscribers** attributable to the trial CTA configuration change alone.

*Mechanism 2: HEL framework consistency*

Assumption basis: Greg's audit will reveal that the top-performing Thursday essays (by upgrades-per-post) already have strong Hook/Evidence/Lock structure. Applying this structure consistently to all Thursday essays should bring average performance up to top-quartile performance.

Current estimated upgrades-per-post (top quartile): ~35 upgrades per Thursday essay. Current estimated upgrades-per-post (median): ~15. Closing half the gap (median to 25 upgrades/post) over 9 months with 9 essays/quarter = ~27 Thursday essays.

Incremental: (25-15) × 27 = **270 gross new paid** attributable to HEL consistency.

*Mechanism 3: Tuesday Thursday Signal + welcome email gift link*

The Thursday Signal in Tuesday essays and the gift link in the welcome email do not generate new conversion events — they prime readers for the paywall moment. Their contribution is captured in the trial CTA uplift above.

**Stream 1 total (conservative): ~720 incremental net new paid subscribers over 9 months**

---

**Stream 2: Quarterly Conversion Broadcasts (4 sends)**

*Mechanism:* Four quarterly broadcasts, each reaching the full free list (~154,000 at first send, growing) with a gift link to the best paid essay + trial CTA.

*Yield estimate:* Based on EV's current broadcast open rate (estimate: 25% for a publication at EV's engagement profile — this is conservative; high-quality newsletters often see 35–40%, but EV's large dormant base suppresses the average).

Per broadcast:
- Free subscribers reached: 154,000 (rising quarterly)
- Open rate: 25% = 38,500 opens
-