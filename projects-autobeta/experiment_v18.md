SIGNATURE: [conversion-optimization, strategist-delegator, paywall-optimization]

---

# EV Paid Subscriber Growth Strategy v6

## One Major Structural Change: Platform Verification Sprint Precedes Everything

**The v5 problem addressed:**

v5 built a calibration-first architecture on a foundation of assumed platform capabilities. It specified Substack navigation paths, A/B test configurations, automated email slot counts, Boost targeting parameters, and segmentation filter mechanics — none of which were verified against what Substack actually offers in April 2026. A strategy that instructs Nathan to navigate to "Settings → Payments → Boost → set daily budget to $16.67/day" is useless if Boost doesn't work that way, or if the feature has changed, or if it's unavailable at EV's tier. A strategy that assumes 3 automated email slots, an A/B test on welcome email subject lines, and engagement-tier filtering that "approximates" the right cohort is a strategy that will fail silently on implementation day.

v6 makes one major structural change: **the entire strategy is preceded by an April Week 1 Platform Verification Sprint — Nathan, 6 hours, structured as a capability audit — that verifies every platform mechanic the remaining 8 months depend on, builds a Verified Capability Map, and flags every gap before a single conversion tactic is deployed.** Where a capability doesn't exist as assumed, the sprint produces the verified workaround or kills the dependent tactic immediately.

This is not a cosmetic addition. It changes:

1. **Which tactics get built** — the Verified Capability Map is the literal input to May's build queue. Tactics that depend on phantom features are replaced in Week 1, not discovered broken in Month 4.
2. **How Nathan's time is allocated** — instead of building infrastructure in parallel across six systems (welcome sequence, gift links, Boost, segmentation, A/B tests, Founding Member tier), Nathan builds in sequence, verifying each capability before the next build begins. This prevents the compound failure mode where six partially-built systems interact unpredictably.
3. **How the team communicates platform constraints** — the Verified Capability Map is a shared, living document that every team member references. When Marija asks "why can't we segment by engagement tier precisely?", the answer is in the map, not in a Slack thread from three months ago.
4. **The honest ceiling of the conversion architecture** — some tactics in v5 depended on Substack capabilities that may not exist as specified. The Platform Verification Sprint establishes the honest ceiling before the growth model is finalised, so the 9,000–11,000 target is built on verified mechanics, not optimistic assumptions.

Everything structurally sound from v5 is preserved: the Calibration Sprint logic, the kill/scale triggers, the HEL framework, the AI delegation model, the growth stream decomposition. What changes is the foundation those structures rest on.

---

## Part 0: April Week 1 — Platform Verification Sprint

### The Sprint Brief

**Who:** Nathan (primary executor), Marija (reviewer, 30-minute final review)
**When:** April 1–4 (Tuesday–Friday of Week 1, allowing Monday April 1 for Nathan's setup)
**Time:** Nathan: 6 hours total across four days. Marija: 30 minutes Friday April 4.
**Output:** A Verified Capability Map — a single shared document (Google Doc, linked from the team's ops hub) that records: (a) the capability as assumed in v5, (b) the verified reality, (c) status (Confirmed / Modified / Unavailable), and (d) the workaround or replacement tactic if status is Modified or Unavailable.

**Why 6 hours is the right budget:** The sprint covers 11 capability areas. Some take 5 minutes to verify (does the Founding Member tier exist?). Some take 45 minutes (what does Substack's engagement filter actually show, and how do you export it?). The 6-hour budget allows 30 minutes per capability area on average, with the remaining time for documentation and the Friday review.

**The principle governing the sprint:** Nathan does not assume. He navigates to the actual Substack dashboard, clicks through every path specified in v5, and records what he finds. If a setting doesn't exist where v5 said it would be, he searches for it in Substack's help documentation, then tests the closest available alternative, then records his finding. He does not speculate about what might be possible — he records only what he can verify by doing.

---

### The 11 Capability Areas and Verification Protocol

**Capability 1: Welcome Email Configuration**

*v5 assumption:* Dashboard → Settings → Email → "Welcome email" → editable body field → save. Automated emails configured at Settings → Email → "Automated emails" → "+ Add automated email" → up to 3 emails with day offsets.

*Verification task (Nathan, 20 minutes):*
- Navigate to Dashboard → Settings → Email. Record what options exist in the email settings section.
- Does a "Welcome email" editable field exist? If yes: record character/word limit if displayed, record whether rich text (links, bold) is supported, record whether personalisation tokens (e.g., {first_name}) are available and the exact token syntax Substack uses.
- Does an "Automated emails" section exist? If yes: how many automated email slots are available? What are the configurable day offsets? Is there a character limit on automated email bodies? Can automated emails include hyperlinks?
- If "Automated emails" does not exist as a discrete section: what drip/sequence capability does Substack offer? Record the actual path and options.

*Likely finding and workaround:* As of early 2026, Substack's welcome email is a single editable field in Settings → Email, not a sequence builder. Automated follow-up emails ("automated emails" with day offsets) are a feature that Substack has been building out but may exist in limited form — some accounts have it, some don't, depending on publication size and tier. If the automated email sequence doesn't exist for EV's account: the workaround is a manual scheduled broadcast to new subscriber cohorts (Nathan exports new subscribers weekly by join date, filters to "joined in last 7 days who are free," sends a manual broadcast — this is slower and requires weekly Nathan time of 15 minutes, but achieves the same result). Nathan records which version applies to EV's account.

*Map entry format:*
```
CAPABILITY 1: Welcome Email / Automated Sequence
Assumed: Single welcome email + up to 3 automated follow-ups with day offsets
Verified: [Nathan fills in]
Status: Confirmed / Modified / Unavailable
Workaround (if Modified/Unavailable): [Nathan fills in]
Build instruction: [Nathan fills in — the specific sequence of dashboard actions to implement the verified version]
```

---

**Capability 2: Gift Link Generation and Post-Read CTA**

*v5 assumption:* Posts → [essay] → three-dot menu → "Share as gift link" → copy URL. Post-read CTA configurable per-post at Posts → [essay] → Edit → "Call to action" section → set CTA text and URL.

*Verification task (Nathan, 15 minutes):*
- Navigate to Posts → any recent paid essay → three-dot menu. Does "Share as gift link" exist? If yes: does it generate a unique URL? Does it expire? Is there a limit on how many gift links can be generated? Record the exact menu label Substack uses (it may be "Gift this post" or similar).
- After generating a gift link: open the link in an incognito browser. What does the reader experience? Does the full paid content display? Is there a CTA at the bottom? If yes: is the CTA configurable per-post, or is it a global setting?
- Navigate to Posts → [essay] → Edit. Is there a "Call to action" section or equivalent? If not: how does EV add a post-read upgrade prompt? Does the paywall CTA at the bottom of free-preview essays carry through to gift-link views, or is it suppressed for gift links?

*Likely finding and workaround:* Gift link generation exists in Substack as of 2025 and is verified for paid posts. The post-read CTA configurability is less certain — Substack may show a generic "Subscribe to [publication]" button at the bottom of gift-link views rather than a configurable CTA. If the CTA is not per-post configurable: the workaround is to add a manual CTA paragraph at the bottom of each essay body before gift-link distribution — a one-paragraph text block with a hyperlink to the trial signup URL. Nathan records the exact wording of what a reader sees at the bottom of a gift-link view.

---

**Capability 3: Free Trial Configuration**

*v5 assumption:* Dashboard → Settings → Payments → enable "Free trial" → set trial length (7 days) → copy trial signup URL.

*Verification task (Nathan, 15 minutes):*
- Navigate to Dashboard → Settings → Payments. Is there a "Free trial" section or toggle? If yes: what are the configurable trial lengths (is 7 days available, or only 14/30)? Does enabling the trial affect the default paywall CTA text across all posts, or only new posts? Is there a unique trial signup URL that can be embedded in emails?
- If free trial exists: start a test trial using a personal email address. Walk through the subscriber experience. What happens at trial expiry? Does the subscriber receive an automatic expiry notification from Substack? Is that notification configurable?
- If free trial does not exist as a configurable option: what is Substack's equivalent mechanism for giving temporary paid access? Record alternatives (e.g., manual "comp" subscriptions, gift subscriptions with a limited duration).

*Likely finding and workaround:* Substack's free trial feature exists but may be called "Free preview" or may only be available for new subscribers (not existing free subscribers). The trial URL may not be a standalone link — it may only surface during the signup flow. If a standalone trial URL doesn't exist: the workaround for existing free subscribers is a "Comp" subscription (Dashboard → Subscribers → [subscriber] → "Grant complimentary subscription" → set end date to 7 days from now). This is not scalable for bulk use, so the workaround for broadcast-level trial offers to existing free subscribers is a gift link to a specific essay (which gives one-post paid access) rather than a full-account trial. Nathan records which mechanism is available and its exact scope.

---

**Capability 4: Substack Boost Configuration**

*v5 assumption:* Dashboard → Settings → Payments → "Boost" → set daily budget → target by category (Technology and AI, Business and Economics) → monitor cost-per-paid-subscriber in Dashboard → Growth → Boost analytics.

*Verification task (Nathan, 20 minutes):*
- Navigate to Dashboard → Settings → Payments. Is there a "Boost" section? If not: search Substack's help documentation for "Boost" and record the correct navigation path.
- If Boost exists: what targeting options are available? Is targeting by category (Technology, Business) available, or is targeting limited to Substack-selected audience matching? What are the minimum daily/monthly budget requirements? What does the cost-per-subscriber analytics view show — is it cost-per-new-free-subscriber or cost-per-new-paid-subscriber? Is there a minimum spend to activate?
- If Boost does not exist or is not available at EV's account tier: what paid acquisition mechanism does Substack offer? Record the verified alternative and its cost structure.
- Critical: determine whether Boost drives new paid subscribers directly, or new free subscribers who then convert. This distinction changes the growth model calculation entirely. Record the verified answer from Substack's own documentation or from the dashboard's explanatory copy.

*Likely finding and workaround:* Substack Boost as of late 2025 is primarily a mechanism for paid publications to acquire new free subscribers by paying to appear in other publications' recommendation slots. The cost metric is typically cost-per-new-subscriber (free), not cost-per-paid-subscriber. The v5 growth model's "$5–8 per paid subscriber" Boost yield assumption may be mischaracterising what Boost actually purchases. If Boost generates free subscribers (not paid): Nathan recalculates the Boost reserve's net paid yield at EV's 3.75% free-to-paid conversion rate → $500/month at $0.50–$2/new-free-subscriber → 250–1,000 new free subscribers/month → 9–37 net new paid/month at 3.75% conversion. This is materially lower than v5's assumption. Nathan records the verified cost-per-subscriber unit and the recalculated growth model impact. This finding flows directly into the revised Stream 2 growth model in Part 3.

---

**Capability 5: Subscription Tier Configuration (Founding Member)**

*v5 assumption:* Dashboard → Settings → Payments → "Add subscription tier" → label as "Founding Member" → set price → enable. This is described as a native Substack feature.

*Verification task (Nathan, 15 minutes):*
- Navigate to Dashboard → Settings → Payments. Is there an "Add subscription tier" option or equivalent? Substack has offered "Founding Member" as a native tier in some configurations — verify whether EV's account has this option enabled.
- If the tier exists: what are the configurable fields (price, label, description, perks list)? Can a Founding Member tier be priced at $500/year? Does it appear as a separate option in the subscription flow, or does it replace the standard tier?
- If the tier does not exist in EV's current account settings: what is the path to enabling it? Is it available to all Substack publications above a subscriber threshold? Does it require contacting Substack support? Record the exact enablement path or the Substack support email to request it.
- If Founding Member tiers are unavailable entirely: the replacement tactic is a "Group subscription" or "Gift subscription" at a custom price point — Nathan records the verified alternative and its implementation path.

---

**Capability 6: Notes — Personal Account vs. Publication Account Publishing**

*v5 assumption:* Azeem publishes Notes from the EV publication account (reaching EV's 160,000 subscribers + algorithmic distribution). The strategy assumes publication Notes receive preferential algorithmic distribution due to EV's established account status.

*Verification task (Nathan, 20 minutes):*
- Log into Substack as the EV publication account. Navigate to the Notes tab. Confirm that Notes published here appear under the EV publication name and avatar, not Azeem's personal account.
- Log into Azeem's personal Substack account (if one exists separately from the EV publication account). Navigate to Notes. Record whether personal account Notes and publication Notes are distinct, and which account has more followers on Substack's social graph.
- Critical question: does Substack's January 2026 algorithm update favour Notes from *publication accounts* with large subscriber bases, or from *individual author profiles* with large follower counts? These are different things. A Note published by "Exponential View" (publication) may distribute differently than a Note published by "Azeem Azhar" (author). Nathan researches this via Substack's changelog or creator documentation and records the verified distribution logic.
- A/B test on Notes: does Substack offer any native A/B functionality for Notes content or timing? (Almost certainly not, but verify.) Record what testing capability exists for Notes.

*Likely finding and workaround:* Substack Notes operates primarily from the author/individual profile, not the publication account. Azeem's personal Substack profile (linked to the EV publication as its writer) is the Notes publishing entity. The follower count on Azeem's personal Substack profile may differ from EV's subscriber count. Notes from Azeem's profile that tag or link to EV posts will reach Azeem's Substack followers + algorithmic distribution — but the 160,000 EV subscribers are email subscribers, not necessarily Substack app followers. Nathan verifies: how many Substack app followers does Azeem's profile have? This number, not 160,000, is the relevant Notes reach metric. He records both numbers.

---

**Capability 7: Subscriber Segmentation and Export**

*v5 assumption:* Dashboard → Subscribers → Filter → "Email engagement" → filter by opens (various approximations for Hot/Warm/Cold cohorts) → export segment → send targeted broadcast.

*Verification task (Nathan, 25 minutes):*
- Navigate to Dashboard → Subscribers → Filter. Record every filter option available. Specifically: does an "Email engagement" filter exist? What are the exact filter parameters (opened any of last N emails — what values of N are available: 3, 5, 10, 30?)?
- Test the filter: apply "opened any of last 10 emails." How many subscribers does this return for EV? Record the number.
- Test a second filter: apply "has NOT opened any of last 10 emails." Record the number.
- Can filters be combined (AND logic)? For example: "opened any of last 10 emails" AND "joined more than 30 days ago" AND "free subscriber"? Record which filter combinations are available.
- Export test: with a filter applied, is there an "Export" button? What format does it export (CSV, email list)? Does the export include the subscriber's email address and engagement data?
- Targeted broadcast test: with a filter applied, is there a "Send email to this segment" option? Or must Nathan export the list and re-import to send? Record the exact workflow for sending a broadcast to a filtered segment.

*Likely finding and workaround:* Substack's subscriber filter as of 2025–2026 offers engagement filters but they are coarser than assumed — the exact "opened ≥6 of last 10" segmentation is not directly available. The available options are likely "opened at least one email in last 30 days" style filters. For the Hot/Warm/Cold cohort segmentation strategy, the verified workaround uses: Hot ≈ "opened at least one email in last 7 days" (proxy for highly engaged), Warm ≈ "opened at least one email in last 30 days" but NOT in last 7 days, Cold ≈ "has not opened any email in last 30 days." Nathan verifies these proxies are achievable with the actual available filters and records the exact filter parameters that produce the most useful approximations.

---

**Capability 8: Post Analytics — Paywall Click Rate and Upgrade Tracking**

*v5 assumption:* Posts → [essay] → Analytics → "Upgrades from this post" count available. Paywall click rate = upgrades / free openers.

*Verification task (Nathan, 15 minutes):*
- Navigate to Posts → any recent Thursday paid essay → Analytics (or the analytics view for that post). Record every metric shown: open count, click count, upgrade count, etc.
- Specifically: does "Upgrades from this post" exist as a metric? Is it labelled differently (e.g., "Conversions," "Paid subscriptions from this post")?
- Does the analytics view distinguish between "paywall clicks" (clicked the paywall CTA but did not complete upgrade) and "completed upgrades" (paid subscriber)? If not: the only measurable metric is completed upgrades from a post, not click-through rate on the paywall CTA.
- Can post analytics be exported or viewed historically for all posts in bulk? Or must Nathan navigate to each post individually? Record the most efficient path to auditing paywall conversion across 12 historical essays.

*Likely finding and workaround:* Substack post analytics shows upgrade counts tied to specific posts, but the "paywall click rate" metric as specified in v5 (clicks on paywall CTA / free openers) may not be directly measurable — Substack may only show completed upgrades, not CTA clicks. If this is the case: the calibration metric shifts from "paywall click rate" to "post-level upgrade rate" (upgrades completed from a given post / free openers of that post). This is a slightly coarser metric but achievable. Nathan records the verified metric definition and adjusts the Calibration Sprint measurement protocol accordingly.

---

**Capability 9: Recommendations Configuration and Mutual Recommendation Mechanics**

*v5 assumption:* Dashboard → Settings → Recommendations → "Add recommendations" → search for publication → add. Mutual recommendations surface EV to new subscribers during the signup flow for partner publications.

*Verification task (Nathan, 20 minutes):*
- Navigate to Dashboard → Settings → Recommendations. Record the current state: how many publications is EV currently recommending? How many are recommending EV in return?
- Test the recommendation flow: add a test publication recommendation (can be removed after). Record the exact dashboard path and any approval workflow (some Substack recommendation agreements require the other publication to accept before the recommendation is active).
- Verify the subscriber flow mechanic: when a new reader subscribes to a publication that recommends EV, where exactly does EV appear? Is it shown during signup, after signup, in a post-signup email? What data (if any) does EV's dashboard show about subscribers acquired through each recommendation partner?
- Dashboard → Growth → record what acquisition source breakdown is available. Does Substack attribute new subscribers to specific recommendation sources, or only to "Recommendations" as an aggregate?

*Likely finding:* Recommendations work as described, but attribution is aggregate (not per-partner). Nathan records the exact subscriber attribution view so the team knows which data to monitor monthly.

---

**Capability 10: Substack Chat / Community Features**

*v5 assumption (from earlier versions):* Substack Chat exists as a paid-subscriber retention and community feature.

*Verification task (Nathan, 10 minutes):*
- Navigate to Dashboard → Settings. Is there a "Chat" or "Community" section? Is Chat currently enabled for EV?
- If Chat is enabled: how is it accessed by subscribers (web only, app only, both)? Is there any analytics on Chat engagement (active users, message count)?
- If Chat is not enabled: what is the path to enabling it? Is it available to all paid publications or only those above a subscriber threshold?
- Does Substack show any data on the correlation between Chat engagement and subscriber retention? If not: record that no direct measurement of this relationship is available within Substack's native analytics.

*Note on v5's claim about Chat:* v5 referenced "Chat retention correlation" as a verified mechanic. This was flagged by the evaluator as unverified. Nathan records the actual Chat capability and removes any retention claims that cannot be verified from Substack's own dashboard.

---

**Capability 11: A/B Testing on Subject Lines and Paywall CTA Text**

*v5 assumption:* Dashboard → Settings → Email → "Welcome email" → "A/B test subject line" toggle for welcome email. For paywall CTA text: Settings → Payments → subscription button text (no native A/B — v5 noted this and proposed alternating monthly).

*Verification task (Nathan, 15 minutes):*
- Navigate to Dashboard → Posts → any draft post → publishing options. Is there a native A/B test option for email subject lines on individual posts? Record the exact location and functionality if it exists.
- Navigate to Dashboard → Settings → Email → Welcome email. Is there a subject line A/B test option? Record whether it exists and how it works (sample size threshold, automatic winner selection, manual winner selection).
- Navigate to Dashboard → Settings → Payments. What is the exact label and location of the subscription button text field? Is it a single text field (no A/B), or is there a variant option?
- Note: Substack's A/B testing for email subject lines exists on individual post sends (not the welcome email specifically). Nathan verifies the exact scope of A/B testing availability and records it.

*Likely finding:* Substack's A/B testing on subject lines is available for individual email broadcasts (when you send a post as an email, you can test subject line variants). It may not be available on the automated welcome email. Nathan records the exact scope and the workaround for testing welcome email subject lines (manually alternating subjects on a monthly cadence and tracking open rates via Dashboard → Broadcasts → [welcome email sends] → open rate by month).

---

### Capability Map Output and Build Queue Generation

**Friday April 4 — Marija's 30-minute review:**

Nathan delivers the completed Verified Capability Map by Thursday April 3 end of day. Marija reviews on Friday April 4 morning (30 minutes). Her job is not to re-verify the findings but to make three decisions:

1. **Which "Unavailable" capabilities require an immediate replacement tactic?** (Any capability that is both Unavailable AND critical-path for the conversion architecture needs a replacement tactic confirmed before Month 2 build begins.)

2. **Which "Modified" capabilities change the growth model materially?** (If Boost cost-per-subscriber is for free subscribers not paid, the Stream 2 growth model ceiling drops. If automated email sequences don't exist for EV's account, the welcome sequence delivery mechanism changes. These affect the honest range in Part 3.)

3. **What is the verified May build queue?** (The list of infrastructure items Nathan builds in May, in priority order, each with a verified implementation path from the Capability Map.)

Marija produces a one-page Build Queue document by Friday April 4 end of day. This document replaces the v5 "Week 6 kill/scale trigger" as the primary decision input for Month 2 strategy deployment. The kill/scale triggers remain in place — they now operate on a foundation of verified, not assumed, mechanics.

**The Capability Map is a living document.** Nathan updates it if Substack changes a feature (this happens). The first update review is scheduled for July 1 (Month 4 midpoint) to catch any platform changes that have occurred since April.

---

## Part 1: Revised Month 1 Calibration Sprint (April 7–30)

With the Platform Verification Sprint completed by April 4, the Calibration Sprint runs April 7–30 on a foundation of verified mechanics. Every measurement protocol and implementation instruction in this section uses the verified paths from the Capability Map, not the assumed paths from v5. Where the Capability Map produced a "Modified" or "Unavailable" finding, the workaround is the implementation instruction.

The five calibration questions remain identical to v5:
1. What is the actual current Thursday post-level upgrade rate? (The metric name may change based on Capability 8 findings — the question doesn't change.)
2. What is the actual trial start rate from the welcome sequence? (Delivery mechanism may be manual broadcasts rather than automated sequence, based on Capability 1 findings — the question doesn't change.)
3. What is the actual trial-to-paid conversion rate? (Trial mechanism may be gift links + comp subscriptions rather than a native trial URL, based on Capability 3 findings — the question doesn't change.)
4. What is the actual post-annual-CTA conversion rate vs. current default? (Annual-first CTA configuration uses the verified path from Capability 5 findings — the question doesn't change.)
5. What is the actual gift-link read-to-upgrade rate from a cold send? (Gift link mechanics use verified path from Capability 2 findings — the question doesn't change.)

The Calibration Sprint structure (Weeks 1–4 of Calibration = April 7–30) and the Biblioteca reporting protocol are carried forward from v5 unchanged, now operating on the verified platform foundation.

---

## Part 2: Conversion Architecture — Substack-Native Only

This section specifies the complete conversion funnel. Every tactic uses only capabilities that will be in the Verified Capability Map before implementation begins. Where a capability's availability is uncertain before the Platform Verification Sprint, the primary tactic and its verified workaround are both specified — the Capability Map determines which one is deployed.

---

### Layer 1: Free Subscriber → Engaged Reader (The Paywall Experience)

**The HEL Framework on Thursday Essays**

Every Thursday paid essay follows the Hook → Evidence → Lock structure. This is the highest-leverage single editorial change in the conversion architecture. It requires no platform capability — it is a writing structure applied to existing Substack post editing (Dashboard → Posts → New post → write → set visibility to "Paid subscribers only" on the section below the paywall line).

**Implementing the paywall line in Substack:**
Post editor → write the free preview section (Hook + Evidence sections, approximately 400–600 words) → click the "Add section divider" button in the editor toolbar → select "Paywall" from the divider options. This creates the paywall break. Content above the line is visible to free subscribers. Content below is gated. The paywall break displays a subscription prompt to free subscribers reading the post.

*The paywall prompt copy:* By default, Substack shows generic "Subscribe to read" copy at the paywall break. The subscription button text is configurable at Dashboard → Settings → Payments → [subscription button text field — verified path from Capability 11]. Nathan sets this to: *"Continue reading — less than $2.50 per essay"*. This is set globally (applies to all paywalled posts) and requires no per-post configuration.

**The Hook paragraph discipline:**

The Hook is the most important single paragraph in each Thursday essay. It must contain: (1) a counterintuitive claim stated in plain language, (2) why that claim matters now (one sentence), (3) an implicit question that the evidence section begins to answer. The Hook is entirely above the paywall — it is what converts free readers to paid. It does no good if it sits below the paywall break.

*Production gate:* Greg's pre-publish checklist (15 minutes, Wednesday before each Thursday essay) includes a mandatory Hook quality check using five questions:
1. Does the first sentence state a claim that most readers would initially disagree with or find surprising?
2. Is the claim falsifiable — could you be wrong, and does the essay explain why you're not?
3. Does the second sentence explain why this matters in the next 12 months (not "in the long run")?
4. Is the Hook free of jargon that a smart non-specialist would need explained?
5. Does reading the Hook create a desire to know more that cannot be satisfied without reading the paid content?

If any answer is No: Greg rewrites the Hook paragraph before Nathan schedules the post. Azeem approves the final Hook in a 3-minute read (this is added to his Thursday morning 10-minute ops check, not a separate task).

**The Evidence section:**

Approximately 400–500 words above the paywall. The Evidence section assembles three or four data points that confirm the Hook's claim is real and serious — but deliberately withholds the explanatory framework that makes sense of them. The paywall tension sentence is the last line of the Evidence section:

*"The pattern in these numbers points to something that most [investors / policymakers / technologists] are systematically misreading — and the misreading has a cost."*

This is the line that makes the paywall feel like a gate to understanding rather than a toll. The analytical tension sentence is structural — it must be present in every Thursday essay, every week, without exception. Greg's checklist includes a sixth question: "Does the last line of the Evidence section create irresolution — does the reader know there is a pattern but not yet what it means?"

**The Lock section (paid):**

The first 300 words below the paywall deliver the explanatory framework. Not a teaser — the actual answer. Paid subscribers who read only the first 300 words below the paywall receive a complete insight. The rest of the essay develops, applies, and extends that insight. This structure rewards paid subscribers who are time-constrained (they get the core value immediately) and incentivises upgrade for free subscribers who have learned to trust that the Lock delivers what the Hook promised.

---

### Layer 2: New Subscriber → Trial Consideration (The Welcome Sequence)

**Implementation path (conditional on Capability 1 findings):**

*If automated email sequence is available (Capability 1: Confirmed):*

Three-email automated sequence configured at Dashboard → Settings → Email → Automated emails:
- Email 1: Day 0 (immediate) — welcome + gift link
- Email 2: Day 5 — paid product demonstration + trial CTA
- Email 3: Day 14 — reading list + annual subscription CTA

Each email is created as a new automated email with the day offset specified. Body text uses rich text editor (links, bold, line breaks all available in Substack's email editor). Personalisation token for first name: {{subscriber.first_name}} — Nathan verifies the exact token syntax from Capability 1 findings and documents it in the ops note for each email.

*If automated email sequence is NOT available (Capability 1: Modified or Unavailable):*

Manual weekly broadcast workflow:
- Nathan exports new free subscribers from the previous 7 days every Monday morning (Dashboard → Subscribers → Filter → Join date: last 7 days → Free tier → Export CSV → record count)
- Nathan creates a manual broadcast to this filtered segment (Dashboard → New post → select "Email only" → select audience as filtered segment → schedule for Monday 11am GMT)
- The broadcast uses Email 1 body content (welcome + gift link)
- Day 5 and Day 14 follow-up emails are sent as additional Monday broadcasts to the same cohorts (cohort from 2 weeks ago receives Email 3, cohort from 10 days ago receives Email 2)
- Marija spot-checks Nathan's cohort labelling monthly (20 minutes) to ensure no cohort receives the wrong email in sequence

This manual workflow requires Nathan approximately 25 minutes per week (vs. ~0 minutes/week once the automated sequence is configured). It is less elegant but fully achievable.

**Email 1 — Day 0: The Gift Essay**

Subject line: "The essay that shows what EV actually is" (subject line A) or "Welcome — one thing to read first" (subject line B)
A/B test mechanism: if Substack's welcome email subject line A/B test exists (Capability 11: Confirmed), Nathan activates it. If not: Nathan manually alternates subject lines weekly for the first 8 weeks and Biblioteca tracks open rates by subject variant. The winner is determined at Week 8 and fixed thereafter.

Body (~180 words):

*"[First name], welcome.*

*EV is where I think out loud about AI, power, and what changes when technology compounds faster than institutions can adapt. Three thousand words every Tuesday. Sharper and more applied every Thursday — that's where the real analysis lives.*

*The essay that best shows what I mean is this one. It's from the paid archive, and I'm sending it to you as a free read:*

*[Gift link — one pre-selected Thursday paid essay, updated quarterly by Greg]*

*Read it. Nothing to buy.*

*If you want the Thursday analysis every week — the framework, the implication, the thing I think most people are getting wrong — the annual subscription is £120 / $120.