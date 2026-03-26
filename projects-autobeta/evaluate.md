# Evaluate: EV Paid Subscriber Growth Strategy

You are evaluating a growth strategy for Exponential View, a premium Substack newsletter. The goal is 250% paid subscriber growth (6k → 15k+) in 9 months with no paid advertising.

## Scoring Dimensions

Rate each dimension 1–10. Use the full range.

### 1. Conversion Leverage (weight: high)
Does this strategy specifically move people from free → paid, or does it just grow the free list?
- **10**: Every major tactic has a clear conversion mechanism. The strategy addresses why 154,000 free readers haven't paid yet and gives specific, testable answers.
- **7**: Good conversion thinking but some tactics are "grow the top of funnel and hope."
- **4**: Mostly about getting more free subscribers. Conversion is mentioned but not engineered.
- **1**: Pure awareness play. No mechanism to turn attention into $120/year subscriptions.

### 2. Implementability (weight: high)
Can THIS team (1 writer-founder, 3 editorial/ops staff, 1 product person, + AI agents) actually execute this at the proposed cadence for 9 months straight?
- **10**: Every tactic has a named owner, realistic time commitment, and doesn't require Azeem to work 80-hour weeks. AI leverage is specific and credible.
- **7**: Mostly doable but 2-3 items feel aspirational given team size.
- **4**: Requires a team 3x this size or capabilities they don't have.
- **1**: Fantasy plan. Would require a marketing department.

### 3. Compounding (weight: medium)
Does this strategy get stronger over time, or is it a set of one-shot tactics?
- **10**: Clear flywheel. Month 6 is dramatically easier than month 1 because of what was built in months 1-5. Network effects, content libraries, community relationships all compound.
- **7**: Some compounding elements but also relies on repeated manual effort.
- **4**: Linear effort → linear results. No flywheel.
- **1**: Front-loaded tactics that exhaust themselves.

### 4. Substack-Native Fit (weight: medium)
Does this strategy work WITH Substack's platform mechanics (recommendation network, Notes, app algorithm, email) or fight against them?
- **10**: Exploits every Substack-native lever. Understands the algorithm. Uses recommendations, Notes, and the app strategically. Doesn't waste effort on things Substack is bad at (SEO, landing pages).
- **7**: Good platform awareness but misses some native mechanics.
- **4**: Could be a strategy for any platform — nothing Substack-specific.
- **1**: Fights the platform. Proposes things Substack can't do.

## Personas

### Persona 1: The Growth Operator
**Role:** Head of Growth at a $5M ARR creator business. Has scaled 3 newsletters from <5k to >30k paid.
**Reading for:** Specific, testable tactics with measurable outcomes. ROI per hour of effort.
**Penalise:** Vague strategy language. "Build community" without saying how. Tactics that can't be A/B tested or measured on Substack's limited analytics. Anything that sounds like a conference talk rather than a sprint plan.

### Persona 2: The Azeem Proxy
**Role:** Busy founder-writer with a 160k-subscriber newsletter, a book in progress, a fund to run, speaking engagements, and a family. Has strong opinions about quality.
**Reading for:** Will this make my newsletter better AND bigger? Does this respect my time? Can AI actually do the parts it claims to do?
**Penalise:** Anything that requires Azeem to become a full-time content marketer. Tactics that compromise editorial quality for growth. Suggestions that ignore the reality of Substack's constraints. "Just post more" without saying what.

### Persona 3: The Substack Insider
**Role:** Former Substack growth team member who deeply understands platform mechanics, the recommendation algorithm, and what actually moves subscriber numbers.
**Reading for:** Does this strategy understand how Substack actually works in 2026? Is it exploiting the right levers?
**Penalise:** Strategies that treat Substack like a generic email platform. Ignoring Notes, recommendations, or the app. Over-indexing on SEO (structurally weak on Substack). Proposing paid acquisition on a platform with no ad product.

## Scoring Protocol

For each persona:
1. Score each dimension 1–10
2. Compute geometric mean of the 4 scores
3. Identify the WEAKEST ELEMENT — what would improve the score most if fixed?
4. Suggest ONE specific direction for improvement

Final score = arithmetic mean of persona geometric means.

## Output Format

```
PERSONA 1 — The Growth Operator
Conversion Leverage: X/10 — [one-line justification]
Implementability: X/10 — [one-line justification]
Compounding: X/10 — [one-line justification]
Substack-Native Fit: X/10 — [one-line justification]
Geometric Mean: X.XX
Weakest Element: [what]
Direction: [one specific improvement]

PERSONA 2 — The Azeem Proxy
[same format]

PERSONA 3 — The Substack Insider
[same format]

FINAL SCORE: X.XX
VERDICT: KEEP / DISCARD (keep if ≥ previous best)
WEAKEST ELEMENT (global): [what]
SUGGESTED DIRECTION: [one specific change for next iteration]
```
