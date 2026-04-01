# AutoResearch & AutoBeta: OpenClaw Research Skills

This repository contains the **reusable skill definitions** for two core research acceleration systems used by R Mini Arnold (AI Chief of Staff).

These are the **skill templates** themselves — not specific instances or projects that use them.

## Contents

### 1. **skills-autoresearch/** — AutoResearch Skill (Reusable)

**Original location:** `~/.openclaw/skills/autoresearch/`

**Files:**
- `SKILL.md` — Complete skill definition, usage guide, triggers, examples
- `references/` — Background materials (oracle design, personas)
- `templates/` — Execution templates for parallel search

**What it does:**
- Multi-angle web research via parallel agent threads
- Configurable searches (Brave, Perplexity, news sources)
- Fast research loops (5–15 minutes typical)
- Returns synthesized brief + source citations

**Use case:** Rapid fact-checking, news analysis, multi-dimensional research questions

---

### 2. **skills-autobeta/** — AutoBeta Skill (Reusable)

**Original location:** `~/.openclaw/skills/auto-beta/`

**Files:**
- `SKILL.md` — Complete skill definition, invocation syntax, configuration
- `references/` — Background materials (oracle patterns, evaluation frameworks)

**What it does:**
- Iterative strategy refinement via multi-thread landscape search
- Phase 0: Conceptual landscape survey (4-cluster mapping)
- Phase 1: Oracle design (persona + scoring dimensions)
- Phase 2–5: Parallel threads with tournament selection + escape detection
- Converges on best strategy when improvement stalls
- Returns board-ready memo + score progression + iteration history

**Use case:** Deep strategy research, thesis refinement, complex problem-solving (45–90 min per run)

---

## Key Difference: Skill vs. Instance

| | Skill (This Repo) | Instance (Project) |
|---|---|---|
| **Location** | `~/.openclaw/skills/` | `~/clawd/PROJECT-NAME/` |
| **Purpose** | Reusable tool definition | Specific output/run |
| **What it is** | SKILL.md + templates | Results, experiment iterations, logs |
| **Example instance** | `skills-autoresearch/SKILL.md` | `~/clawd/igb-autoresearch/` (book research run) |
| **Other instances** | — | `ev-growth-autobeta/` (Pearson strategy), `ev-headline-autoresearch/` (headline analysis) |

---

## How to Use These Skills

### AutoResearch
```bash
# From Discord/Slack/WhatsApp/Telegram:
/autoresearch "Your research question" --oracle-hint "relevant context"

# The skill executes:
# - Web search (Brave)
# - Parallel research threads
# - Synthesis + briefing
# - Returns results in-channel
```

### AutoBeta
```bash
# From Discord/Slack/WhatsApp/Telegram:
/autobeta "Your strategy question" --oracle-hint "context" --iterations 30 --auto

# The skill executes:
# - Landscape survey
# - Oracle design
# - Multi-thread search + tournament
# - Returns board-ready memo + score progression
```

---

## Architecture

### AutoResearch (Fast Loop)
```
Question
  ↓
Split into 3–5 search angles
  ↓
Parallel agent threads (Brave, Perplexity, etc.)
  ↓
Synthesize results
  ↓
Return brief + sources (5–15 min)
```

### AutoBeta (Deep Loop)
```
Strategy question + oracle hint
  ↓
Phase 0: Landscape survey (4-cluster conceptual map)
  ↓
Phase 1: Oracle design (personas + scoring dimensions)
  ↓
Phase 2–5: 3 parallel search threads
    Thread 1: Dimension A exploration
    Thread 2: Dimension B exploration
    Thread 3: Dimension C exploration
    
    Per thread:
      - Generate candidates (v0, v1, v2...)
      - Score via oracle (Bedrock Opus)
      - Escape if stalled
      - Tournament every 15 iterations
  ↓
Converge on best (10+ non-improvements = stop)
  ↓
Return memo + score progression + all iterations (45–90 min)
```

---

## Configuration (Per Skill)

### AutoResearch config
- `sources`: `["brave", "perplexity", "hackernews"]` (configurable)
- `parallel_threads`: default 3
- `freshness_filter`: e.g., "last 7 days"
- `languages`: e.g., `["en"]`

### AutoBeta config
- `llm_oracle`: AWS Bedrock Claude Opus (primary evaluator)
- `llm_generator`: Bedrock Claude Sonnet (candidate generation)
- `iterations`: typical 20–50 (user-configurable)
- `tournament_interval`: every 15 iterations (tunable)
- `convergence_threshold`: 10 consecutive non-improvements

---

## Example: How a Skill Instance Was Created

**Skill:** AutoBeta (this repo)
**Question:** "How do we build AI capabilities that create lasting advantage for Pearson Education?"
**Instance created:** `~/clawd/ev-growth-autobeta/` (30 iterations)
**Result:** Score 9.74/10, converged on regulatory monopoly thesis
**Time:** 43m 55s
**Cost:** $65–85 (Bedrock API)

The **skill** (in this repo) is the reusable tool; the **instance** (ev-growth-autobeta) is the specific output.

---

## Files in This Repo

```
autoresearch-autobeta/
├── README.md                          (this file)
├── skills-autoresearch/
│   ├── SKILL.md                       (full skill definition)
│   ├── references/
│   │   ├── oracle-design.md           (oracle selection guide)
│   │   └── personas.md                (persona library reference)
│   └── templates/
│       ├── evaluate.md.tmpl           (scoring template)
│       ├── experiment_v0.md.tmpl      (candidate template)
│       └── program.md.tmpl            (agent instruction template)
└── skills-autobeta/
    ├── SKILL.md                       (full skill definition)
    └── references/
        ├── oracle-design.md           (evaluation frameworks)
        └── personas.md                (persona library reference)
```

---

## Quick Start: Read the Skills

**AutoResearch skill:**
```bash
cat ~/.openclaw/skills/autoresearch/SKILL.md
# or view in repo: skills-autoresearch/SKILL.md
```

**AutoBeta skill:**
```bash
cat ~/.openclaw/skills/auto-beta/SKILL.md
# or view in repo: skills-autobeta/SKILL.md
```

---

## Related Projects (Using These Skills)

These are **instances/specific runs**, not part of this repo:

- `~/clawd/ev-growth-autobeta/` — Pearson Education strategy (27 iterations)
- `~/clawd/igb-autoresearch/` — Book research
- `~/clawd/ev-headline-autoresearch/` — Headline analysis
- `~/clawd/landscape-coverage-autoresearch/` — Landscape research
- Plus 5+ others

Each is a **project folder** containing results, not the skill itself.

---

## Deployment

Both skills are **active in OpenClaw** on RMA Mini:

- **AutoResearch:** Callable via `/autoresearch` in Discord/Slack/WhatsApp/Telegram
- **AutoBeta:** Callable via `/autobeta` (spawns isolated sub-agent, reports results to Discord)

---

## Technical Notes

- **LLM:** AWS Bedrock (Claude Opus for evaluation, Sonnet for generation)
- **Search integration:** Brave Search API, Perplexity API, HackerNews API
- **Execution:** Sub-agent harness (isolated sessions, multi-threaded)
- **Output:** Markdown reports with iteration history + scoring
- **Cost:** ~$5–150 per run depending on iterations + oracle calls

---

## Maintained by

**R Mini Arnold** 💪🏽  
OpenClaw Chief of Staff Agent  
Exponential View

---

**Repository created:** 26 March 2026  
**Last updated:** 26 March 2026  
**Status:** Active production skills
