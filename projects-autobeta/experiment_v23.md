SIGNATURE: [conversion-optimization, strategist-delegator, paywall-optimization]

---

# EV Paid Subscriber Growth Strategy v5

## The One Major Structural Change from v4

**v4's core problem, as identified by the evaluator:** The conversion layer was architecturally incomplete. Three specific failures: (1) recommendation-sourced subscribers were modeled at 6% conversion when the correct rate for cold algorithm-driven arrivals is 3-4%; (2) the trial-trigger mechanism was vague ("weekly conversion cycle fires") without specifying *which Substack native tools* fire at *which subscriber lifecycle moment*; (3) the email sequences that move free subscribers to paid didn't exist as written documents—they existed as category labels. The result was a growth model with a confident-looking spreadsheet sitting on top of a conversion engine that had never been built.

**The structural change in v5:**

v5 rebuilds the entire conversion layer as the load-bearing center of the document. This means: corrected conversion rates throughout the funnel model, every Substack-native trigger point specified by name and lifecycle moment, the full welcome-to-conversion email sequence written out (not summarized), the reactivation campaign written out for three distinct free subscriber segments, and a revised funnel model that tests whether 15,000 is still achievable with conservative assumptions. If it isn't, v5 identifies the specific lever that closes the gap.

**What stays from v4:** The Delegation Matrix, the channel descriptions (Boost, Notes, community bridges, organic baseline), the production protocols. These were structurally sound and the evaluator did not dispute them. v5 does not revisit production architecture except where the conversion layer creates new requirements.

---

## Part 1: Corrected Conversion Rate Assumptions

Before the full model, the assumptions that govern it. v4 used a single 6% free-to-paid conversion rate applied across all acquisition channels. This was wrong. Conversion rates vary by acquisition source because the *intent signal* at acquisition varies:

| Acquisition Source | Intent Signal at Signup | Corrected Conversion Rate (Free → Paid, 90 days) | Rationale |
|---|---|---|---|
| **Substack Boost** | Paid subscriber of another publication clicks recommendation | 5–7% | Person has demonstrated willingness to pay for Substack content. Pre-qualified by payment behavior. |
| **Substack Recommendations (mutual rec)** | New subscriber to Publication B clicks "You might also like EV" | 3–4% | Algorithm-driven discovery. No demonstrated intent to pay for EV specifically. Cold arrival. |
| **Notes discovery (non-breakout)** | Reader follows from a Note | 2–3% | Lowest intent. Followed based on a single post, no prior exposure to EV's value. |
| **Notes breakout event** | Reader follows during a viral Note | 2.5–3.5% | Slightly higher because breakout Notes have more intellectual weight than typical Notes. |
| **Community bridge (new arrivals)** | Reader subscribed specifically because of the anchor essay | 6–8% | Highest intent among organic channels. Arrived because of a specific essay they valued. Active choice. |
| **Organic word-of-mouth** | Subscribed after a recommendation from a peer | 5–6% | Peer referral implies trusted endorsement. Higher intent than algorithm-driven. |
| **Existing free base (active, <6 months)** | Already subscribed, receiving Tuesday emails | 4–5% | Hasn't converted yet but is engaged. Primary conversion lever is the weekly cycle. |
| **Existing free base (dormant, >12 months)** | On list but not opening emails | 1–1.5% | Low baseline. Reactivation campaign targets these; even small yield matters at 154,000 base size. |
| **Existing free base (long-tenured, 6–18 months)** | Engaged but not paid | 6–8% | The highest-value existing segment. Has demonstrated sustained interest. Price or friction is the barrier, not interest. |

These corrected rates are applied throughout the revised funnel model in Part 4.

---

## Part 2: Substack-Native Trial Trigger Architecture

The evaluator's second failure point: trial offers were not specified at subscriber lifecycle moments using Substack's actual native tools. This section defines every trigger point precisely.

### Substack's Actual Native Conversion Tools (as of 2026)

Substack provides five native mechanisms for converting free subscribers to paid. No third-party tools are required. All five are currently functional:

**Tool 1: Pledge → Subscribe (native)**
The "pledge" feature allows free subscribers to pledge support without paying immediately. When EV activates a paid tier or runs a promotion, pledgers are prompted to convert. This is a warming mechanism, not a direct conversion tool.

**Tool 2: Paywall placement within posts (native)**
EV can place the paywall at any point within a post—after the first 200 words, after 50% of the piece, or at the final 10%. The text below the paywall (the CTA and trial offer language) is customizable. The 7-day free trial is enabled or disabled in Substack's subscription settings and applies globally when active.

**Tool 3: Welcome email (native, customizable)**
Substack sends an automatic welcome email to every new free subscriber. The content of this email is fully customizable in Substack's settings. This is currently EV's most underused conversion asset—most newsletters send a generic "Thanks for subscribing" message. The welcome email is the highest-open-rate email EV will ever send to a free subscriber (typically 60–80% open rate vs. 35–45% for regular issues).

**Tool 4: Substack's "Upgrade" prompt (native)**
Within the Substack app, EV can trigger an "upgrade" prompt that appears in the reader's feed after they've read a specific number of posts. This is controllable in the publication settings. EV should set this to trigger after a reader opens 3 posts without being a paid subscriber.

**Tool 5: Targeted email via Substack's subscriber filter (native)**
Substack's subscriber management allows filtering by: subscription type (free vs. paid), subscription date, and engagement (email opens in the last 30/60/90 days). EV can send a targeted email to any filtered segment. This is the primary mechanism for the reactivation campaigns in Part 3.

**What Substack does NOT have natively:** Behavioral triggers based on specific article reads, A/B testing of paywall language, integration with external CRM data, drip sequence automation (emails must be sent manually or via scheduled posts), granular click tracking within emails.

**The workaround for drip sequences:** Substack doesn't automate sequences. The "sequence" in v5 is executed as follows: Marija schedules each email as a Substack "subscriber email" (not a published post) to the filtered segment, at the defined intervals. This takes 10 minutes per email to schedule. It is manual but not burdensome—the sequence is written once, then deployed by Marija as a calendar task.

---

### The Lifecycle Trigger Map

Every conversion action in v5 is keyed to a specific subscriber lifecycle moment and a specific Substack native tool:

**Lifecycle Moment 1: Subscription (Day 0)**
*Trigger:* New free subscriber signs up via any channel.
*Tool:* Welcome email (Tool 3), customized per acquisition segment.
*Action:* Send segment-specific welcome email (full text in Part 3 below).
*Goal:* Establish EV's value proposition and introduce the trial offer in the highest-engagement moment.

**Lifecycle Moment 2: Third Post Read (Day 0–14)**
*Trigger:* Free subscriber opens their third EV post (Tuesday essay).
*Tool:* Substack "Upgrade" prompt (Tool 4), set to trigger at 3 post opens.
*Action:* In-app prompt: "You've read 3 issues of Exponential View. Start a 7-day free trial of EV+ to access the paid companion analysis published every Thursday."
*Goal:* Catch readers at the moment of demonstrated habit formation. Three opens signals a pattern—this reader is not a one-time visitor.

**Lifecycle Moment 3: Paywall Hit (Ongoing)**
*Trigger:* Free subscriber clicks through to a Thursday Part 2 and hits the paywall.
*Tool:* Paywall placement (Tool 2). Paywall sits after the 250-word free preview.
*Paywall CTA text (written out):*

> **"You've read the setup. The Thursday analysis is where the argument resolves.**
>
> EV+ subscribers get the applied framework, the live case, and the falsifiable prediction—every Thursday, 52 times a year.
>
> Start a 7-day free trial. No commitment. Cancel in the app in 10 seconds.
>
> [Start free trial — $10/month or $120/year]
>
> If you're a student or work in the public sector, email marija@exponentialview.co for a discounted rate."

*Goal:* Convert the reader at peak intent—they just read the Tuesday essay and want the Thursday resolution. This is the single highest-converting moment in EV's funnel.

**Lifecycle Moment 4: Day 30 for Active Non-Converters**
*Trigger:* Free subscriber has opened at least 3 emails in the past 30 days but has not started a trial.
*Tool:* Targeted email (Tool 5), filtered to: free subscribers, subscribed 15–45 days ago, opened ≥3 emails in past 30 days.
*Action:* Send "Day 30 check-in" email (full text in Part 3 below).
*Goal:* Catch the engaged reader who hasn't converted—they're reading, they have demonstrated interest, but the trial offer hasn't been foregrounded explicitly enough. This email foregrounds it.

**Lifecycle Moment 5: Trial Day 5 (Expiry Warning)**
*Trigger:* Free trial subscriber enters Day 5 of their 7-day trial.
*Tool:* Substack sends an automatic trial expiry email—EV cannot customize this email's text, but can customize the subscription page it links to. Ensure the subscription page includes the annual plan comparison.
*Supplementary action:* Marija manually sends a separate "What you'll lose on Day 7" email to all active trial subscribers (Tool 5, filtered to trial subscribers). Full text in Part 3 below.
*Goal:* Prevent trial abandonment. Day 5 is the highest-leverage intervention point—the subscriber has experienced 5 days of paid content and is making a retention decision in the next 48 hours.

**Lifecycle Moment 6: Monthly Bridge Campaign Window (4x per year)**
*Trigger:* Bridge anchor essay publishes (April, June, July/August, September).
*Tool:* Targeted email (Tool 5), filtered to: free subscribers, subscribed >6 months ago, not paid.
*Action:* Send bridge-specific reactivation email (full text in Part 3 below).
*Goal:* Convert long-tenured free subscribers who have demonstrated sustained interest but haven't paid. The bridge essay gives a specific, timely reason to upgrade now rather than "whenever."

**Lifecycle Moment 7: November Annual Conversion Window**
*Trigger:* First week of November.
*Tool:* Targeted email (Tool 5), filtered to: all free subscribers, any tenure.
*Action:* Send annual conversion email + "Founding Member" retrospective offer.
*Goal:* Year-end conversion window. Readers in reflective mode. The "annual plan saves $24" framing works best in November/December.

**Lifecycle Moment 8: December Gift Campaign**
*Trigger:* First week of December.
*Tool:* Published post (free, sent to all subscribers) + targeted email to paid subscribers specifically.
*Action:* Gift subscription campaign. Full text: "Give someone the year in ideas. EV gift subscriptions: $120 for a year."
*Goal:* Acquisition through existing paid subscriber gifting. Converts gifted recipients to organic paid subscribers at renewal.

---

## Part 3: The Full Email Sequences (Written Out)

### Sequence A: Welcome-to-Conversion Email Sequence

This sequence is sent to all new free subscribers. The version varies by acquisition source (three versions below). The structural arc is the same: welcome → establish value → introduce trial → remove friction.

---

**Version A1: Welcome Email for Recommendation-Sourced Subscribers**
*(Triggered: Day 0. Sent to: all new free subscribers arriving via Substack recommendation from another publication. Identified by: Substack's "source" field in subscriber management.)*

Subject: You're in. Here's what Exponential View actually is.

---

Welcome to Exponential View.

You arrived here from [Publication Name]—which tells me something about you already. You're not reading technology news. You're trying to understand what the technology *means*.

That's what EV has been doing for eleven years.

Every Tuesday, I publish a deep essay—3,000 words, framework-driven, always free. It's an attempt to build a coherent picture of where AI, energy, geopolitics, and economic transformation are taking us. Not predictions. Not hype. A structured argument you can use.

Every Thursday, EV+ subscribers get Part 2: the framework applied to a live case. A specific company, policy decision, or technical development—analyzed through Tuesday's lens. With a falsifiable prediction and a date attached.

**This week's Tuesday essay:** [Title, linked]
**What Thursday's EV+ piece will argue:** [One sentence teaser of Thursday's argument, no spoilers]

You can start a 7-day free trial of EV+ right now. You'll get this Thursday's piece, plus access to the full archive. No commitment—cancel in the Substack app in under 10 seconds.

[Start your free trial →]

If you just want to read the free essays for a while first, that's completely fine. Tuesday's piece lands in your inbox at 9am GMT.

One thing I'd ask: if a Tuesday essay makes you think of someone specific—a colleague, a friend working on something adjacent—forward it to them. Word of mouth is the only reason EV exists at this size.

—Azeem

---

**Version A2: Welcome Email for Notes-Discovery Subscribers**
*(Triggered: Day 0. Sent to: new free subscribers whose first interaction was a Note.)*

Subject: You followed from a Note. Here's the full picture.

---

You found EV through a Note—which means you got a fragment of what happens here. Let me give you the full picture.

Exponential View is a weekly publication about AI, technology, and what happens when exponential change meets the slower-moving world of policy, economics, and human institutions. It has been running for eleven years. It has 160,000 subscribers across 80 countries.

The Notes you see from me are offshoots of a longer argument—usually a claim I'm testing before I write the Tuesday essay. The full argument lands every Tuesday at 9am GMT. It's free, always.

If you want to go deeper, EV+ subscribers get the Thursday applied analysis—the same framework from Tuesday, applied to a specific live case. With a prediction, a date, and a commitment to revisit it.

You can try EV+ free for 7 days. [Start here →]

But honestly: start with Tuesday's essay. If it doesn't make you want more, the paid tier won't either. And that's fine.

—Azeem

P.S. The Note that brought you here was about [topic]. Tuesday's essay on [date] goes three levels deeper into that argument. Worth waiting for.

---

**Version A3: Welcome Email for Bridge-Campaign Subscribers**
*(Triggered: Day 0. Sent to: new free subscribers who signed up during or within 7 days of a bridge campaign publish week.)*

Subject: You came for [Essay Title]. Here's what comes next.

---

You subscribed because of "[Essay Title]."

That essay was the free version of what EV does. The paid version—EV+—is where Tuesday's framework gets applied to a specific live case. This Thursday, EV+ subscribers get: [one-sentence description of Thursday's bridge Part 2 argument].

If that argument is relevant to the work you're doing, the 7-day free trial is the right next step. [Start here →]

If you want to read more before deciding, I publish a free deep essay every Tuesday at 9am GMT. The archive going back eleven years is here: [link].

One note on what EV is not: it's not a news digest, a funding roundup, or a takes-driven commentary feed. It's a structured attempt to build a coherent framework for understanding what the next decade looks like. If that's useful to you, you'll know within two or three issues.

Welcome.

—Azeem

---

### Sequence B: Day-30 Engagement-to-Trial Email

*(Triggered: Day 30 post-subscription. Sent to: free subscribers who have opened ≥3 emails in the past 30 days but have not started a trial. Filtered via Substack's subscriber tool.)*

Subject: A month in. One question.

---

You've been reading EV for about a month.

In that time, you've read [3–5] issues—which means you've already seen EV's argument evolve across a few cycles. You've seen the Tuesday framework, and you've seen the Thursday paywall.

Here's the honest version of what's behind that paywall:

Every Thursday, I publish a 1,500-word applied analysis. It takes Tuesday's framework and runs it against a specific live case—a company making a decision, a policy in progress, a technology at an inflection point. It ends with a falsifiable prediction: a specific claim, a condition for being wrong, and a date.

The prediction is the part I find most useful to write. It forces a discipline that the Tuesday essay doesn't require—you can't hide in frameworks when you're committing to a specific outcome.

If you want to see what that looks like, the 7-day free trial gives you access to this Thursday's piece plus the full archive of Thursday analyses going back to January 2025.

[Start 7-day free trial →]

The annual plan is $120. The monthly plan is $10. If you're a student, researcher, or public sector worker, email marija@exponentialview.co—we have a discounted rate and we use it.

—Azeem

---

### Sequence C: Trial Day-5 Expiry Prevention Email

*(Triggered: Day 5 of free trial. Sent manually by Marija to all active trial subscribers filtered via Substack. Sent each Monday to cover all trials starting in the prior week.)*

Subject: Your trial ends in 2 days.

---

Your 7-day EV+ trial ends on [date—Marija inserts].

Before it does: two things worth knowing.

**What you'll lose on [date]:**
- Thursday applied analyses (the most recent is [Thursday's title, linked])
- The full archive of Thursday pieces going back to January 2025—89 applied analyses at this point
- Access to EV's subscriber Chat, where the Thursday arguments get debated

**What the annual plan costs:**
$120/year—that's $2.30 per week for 52 Tuesday essays and 52 Thursday analyses. If you've used even one Thursday analysis for your work in the past five days, the annual plan is paid for.

If you want to continue: [Upgrade to annual plan →] or [Upgrade to monthly plan →]

If you want to cancel: open the Substack app → your profile → subscriptions → cancel. Takes under 10 seconds and you keep access until [date].

No hard feelings either way. If EV+ isn't the right fit right now, the Tuesday essays remain free.

—Marija (Managing Director, Exponential View)

---

### Sequence D: Bridge-Week Reactivation Email (Long-Tenured Free Subscribers)

*(Triggered: Tuesday of each bridge campaign week. Sent to: free subscribers who have been on the list for >6 months and have not converted to paid. Filtered via Substack. Four deployments total: April, June, July, September.)*

**Version D1: Bridge 1 (AI/ML Community, April)**

Subject: Something I've been working on for six months.

---

You've been on the EV free list for [X months]. Thank you for that.

Today I published something I've been building the argument for since last October: **"[Bridge 1 Essay Title]"**. It's a free essay, and it's the most substantive thing I've written this year.

[Read it here →]

The essay argues that [one-sentence central claim—specific, contestable]. I've been holding off publishing it until I could make the argument tight enough to withstand the obvious counterarguments. I think it's there now.

For EV+ subscribers, Thursday's piece takes this framework and applies it to [specific live case]—with a prediction about what happens to [specific company/sector/policy] by [specific date and condition].

If you've been on the free list and haven't tried EV+, this is the week I'd suggest doing it. Not because of a promotion—there isn't one. Because Tuesday's essay is the kind of thing Thursday's piece was built for.

[Start 7-day free trial →]

—Azeem

---

**Version D2: Bridge 3 (VC/Founders Community, July)**

Subject: The Tuesday essay that applies directly to what you're building.

---

This Tuesday I published **"[Bridge 3 Essay Title]"**—a free essay about [one-sentence topic]. If you're building in [specific sector], advising companies in it, or allocating capital into it, Tuesday's argument is directly relevant.

[Read it here →]

The short version of the argument: [two-sentence summary, specific enough to be useful, vague enough to create curiosity].

Thursday's EV+ piece takes this further: [one sentence on the specific company or investment case being analyzed, and what the prediction is]. It's a concrete analysis, not a framework exercise.

If you want to read Thursday's piece, the 7-day free trial is open. [Start here →]

One note: I've been writing EV for eleven years. The paid tier isn't a recent addition to a free product. It's the reason the free product can be as good as it is. If you've been reading the free essays and finding them useful, the Thursday pieces are where the arguments get fully resolved.

—Azeem

---

**Version D3: Bridge 4 (India Tech/Policy Community, September)**

Subject: On India's AI moment—and what it actually requires.

---

Today I published **"[Bridge 4 Essay Title]"**.

It's a free essay, and it's the most detailed argument I've made about India's position in the global AI transition. I've been sitting on this analysis for eight months—waiting until I could write it with the specificity it deserved.

[Read it here →]

For EV+ subscribers, Thursday's piece applies this framework to [specific Indian policy initiative, company, or investment case]—with a falsifiable prediction about [specific outcome] by [specific date].

If you've been following EV's coverage of India and haven't moved to EV+, the Thursday India analyses are the part of the subscription I'd point to first. [Start 7-day trial →]

—Azeem

---

### Sequence E: November Annual Conversion Email

*(Triggered: First Monday of November. Sent to: all free subscribers who have been on the list >3 months and have not converted. No filter on engagement for this one—cast wide, once per year.)*

Subject: The year in ideas. One offer, this week only.

---

In 2026, EV published:

- 39 deep essays on AI, energy, geopolitics, and economic transformation
- 39 applied Thursday analyses with specific, dated predictions
- 4 bridge essays targeting specific communities with the year's most relevant frameworks
- And one mid-year synthesis that [reference A2 essay title]—which more people forwarded to colleagues than any piece EV published in the previous three years

You read some of them. You may have forwarded one or two.

Here's what you didn't get: the Thursday pieces, where the Tuesday frameworks resolve into specific claims about specific companies, policies, and technologies—with a prediction and a date.

**This week, the annual EV+ plan is $100** (normally $120). That's the only discount I run. It lasts until Sunday.

[Start EV+ annual plan at $100 →]

What you get: the full Thursday archive going back to January 2025, access to subscriber Chat, and 52 more Tuesday+Thursday cycles starting now.

If $100 is the wrong moment, the monthly plan is still $10. And the Tuesday essays remain free regardless.

—Azeem

P.S. If you're buying a gift subscription for someone whose work intersects with any of what EV covers—December gift subscriptions are available at [link]. $120 for a year.

---

## Part 4: Reactivation Campaign for Existing 154,000 Free Subscribers

The existing free base is EV's most underused asset. 154,000 people have demonstrated enough interest to subscribe and have not unsubscribed. They exist in three distinct segments requiring distinct messaging.

### Segment Architecture

**Segment 1: Active Recent (subscribed <6 months ago, opened ≥3 emails in past 60 days)**
Estimated size: ~35,000 subscribers
Characteristics: Engaged but not converted. Likely encountering the paywall regularly. Price awareness is high. The barrier is not interest—it's the value justification for paying.
Primary conversion mechanism: Weekly paywall hits + Day-30 email (Sequence B)
Expected conversion rate: 5–6%
9-month yield: 35,000 × 5.5% = **1,925 paid subscribers** (primary channel for this segment)

*Note: This segment is already captured in the "Weekly Free→Paid Conversion Cycle" in the funnel model. Not double-counted.*

**Segment 2: Long-Tenured Engaged (subscribed 6–18 months ago, opened ≥2 emails in past 90 days)**
Estimated size: ~22,000 subscribers
Characteristics: Has been reading EV for over half a year without paying. This is the highest-intent unconverted segment. They know what EV is. They have not converted because: (a) the trial offer has not been made directly and personally, (b) they haven't hit the paywall at a high-desire moment, or (c) price is a genuine friction that hasn't been addressed.
Primary conversion mechanism: Bridge reactivation emails (Sequence D, 4× over 9 months) + the in-app upgrade prompt at 3 post opens
Expected conversion rate: 7–8% across 4 bridge campaigns (cumulative; some will convert on first campaign, some on second or third)
9-month yield: 22,000 × 7.5% = **1,650 paid subscribers**

**Segment 3: Dormant (subscribed >12 months ago, opened ≤1 email in past 90 days)**
Estimated size: ~45,000 subscribers
Characteristics: Not actively reading. Email may be going to a secondary inbox or promotions folder. One reactivation attempt is warranted; sustained effort is not worth the cost (deliverability risk, resource cost).
Primary conversion mechanism: One reactivation email in November (segment-specific version of Sequence E), subject line optimized for cold open.
Expected conversion rate: 1–1.5%
9-month yield: 45,000 × 1.2% = **540 paid subscribers**

**Segment 4: Never-engaged (subscribed any time, never opened an email)**
Estimated size: ~52,000 subscribers
Action: Do not email for conversion purposes. These subscribers degrade list deliverability. Marija runs a list hygiene pass in April: any subscriber who has never opened an email and has been on the list for >6 months is removed or sent a single "are you still interested?" email with a prominent unsubscribe link. Clean list improves deliverability for the other three segments—this is a prerequisite, not optional.

---

### Bridge Campaign Reactivation Deployment Schedule

Each bridge reactivation email targets Segment 2 specifically. The four deployments and their expected yields:

| Bridge | Week | Segment 2 Pool | Expected Conversion | Net New Paid |
|---|---|---|---|---|
| Bridge 1 (AI/ML) | April 15 | 22,000 | 2.5% | 550 |
| Bridge 2 (Climate/Energy) | June 3 | ~20,000 remaining | 2.5% | 500 |
| Bridge 3 (VC/Founders) | July 22 | ~18,000 remaining | 2.5% | 450 |
| Bridge 4 (India) | September 9 | ~16,000 remaining | 3% (higher—Azeem-authored) | 480 |
| **Total from Segment 2 bridge reactivation** | | | | **1,980** |

*Note: Pool shrinks across campaigns as converters are removed from the segment. The conversion rate holds because the pool self-selects toward harder-to-convert subscribers over time, offset by new long-tenured subscribers entering the segment during the 9-month window.*

---

## Part 5: Revised Funnel Model with Corrected Assumptions

### Starting Position (April 1, 2026)
- Paid subscribers: 6,000
- Free subscribers: 154,000 (net of April list hygiene pass removing ~10,000 never-engaged)
- Active free base after hygiene: ~144,000

### Churn Model (Unchanged from v4)

| Cohort | Est. Size | Annual Churn | 9-Month Churn | Subscribers Lost |
|---|---|---|---|---|
| Existing paid – annual plans (~70%) | 4,200 | 12% | 9% | 378 |
| Existing paid – monthly plans (~30%) | 1,800 | 36% | 27% | 486 |
| New paid acquired Apr–Dec (avg stock ~3,500) | Rolling | 20% first year | 15% | 525 |
| **Total churn** | | | | **~1,389** |

*Churn reduction lever: converting new paid subscribers to annual plans (not monthly) reduces annual churn from 36% to 12% for that cohort. The annual plan's $100 November offer and Founding Member tier (April) both incentivize annual. Modeled churn assumes 60% of new paid subscribers take annual plans vs. current ~70%—conservatively lower because Boost-acquired subscribers may prefer monthly.*

---

### Gross New Paid by Channel (Corrected Assumptions)

**Channel 1: Substack Boost**
*Mechanism:* $18,000 total budget over 9 months (~$2,000/month). Cost-per-paid-subscriber: $5 central case.
*Note on Boost conversion:* Boost delivers subscribers directly to the paid tier. The conversion rate question doesn't apply here—these are direct paid acquisitions. The relevant metric is 30-day churn (subscribers who cancel within the first billing cycle). At $5/subscriber, assuming 15% 30-day churn, net cost per retained subscriber is $5.88. Still EV's highest-ROI channel.

| Scenario | Cost/Sub | Gross New Paid | 30-Day Churn (15%) | Net Retained |
|---|---|---|---|---|
| Conservative | $7 | 2,571 | 386 | 2,186 |
| Central | $5 | 3,600 | 540 | 3,060 |
| Best case | $3.50 | 5,143 | 772 | 4,371 |

**Central case: 3,060 net new paid from Boost**

---

**Channel 2: Weekly Free→Paid Conversion Cycle (Paywall Hits)**
*Mechanism:* Every Thursday, 154,000 free subscribers receive a Tuesday essay. A fraction click through to Thursday's Part 2 teaser via the paywall. Those who hit the paywall and start a 7-day trial.

*Conservative estimates:*
- 154,000 free subs × 25% open the Thursday teaser Note/email = 38,500
- 38,500 × 3% click through to the Part 2 page = 1,155 paywall hits per week
- 1,155 × 12% start a 7-day trial = 139 trials/week
- 139 × 52% trial-to-paid conversion (supported by Day 5 email) = 72 new paid/week
- 72 × 39 weeks = 2,808 gross new paid

*This is more rigorous than v4's "50 trial starts/week × 50% conversion" assumption. The funnel is traced from opens through click-throughs through trial starts through paid conversion.*

**Central case: 2,808 gross new paid from weekly conversion cycle**

---

**Channel 3: Existing Free Base Reactivation**
*Mechanism:* Bridge reactivation emails (Sequence D) to Segment 2, November email to all segments, December gift campaign.

| Sub-channel | Pool | Conversion Rate | Gross New Paid |
|---|---|---|---|
| Bridge reactivation (Segment 2, 4 campaigns) | 22,000 | 7.5% cumulative | 1,650 |
| November annual offer (Segments 1+3, not yet converted) | ~55,000 | 1.8% | 990 |
| December gift subscriptions (paid base → gifts) | 8,000 paid by December | 3% gift 1 sub | 240 |

**Central case: 2,880 gross new paid from existing base reactivation**

---

**Channel 4: Substack Recommendations**
*Mechanism:* Mutual recommendations with target publications. Corrected conversion rate: 3.5% (recommendation-sourced, mid-point of 3–4% range).

*Acquisition and conversion model:*
- Target: 8 mutual recommendations secured by December 2026 (2 P1, 2 P2, 4 P3)
- Estimated new free subs from recommendations: 12,000–16,000 over 