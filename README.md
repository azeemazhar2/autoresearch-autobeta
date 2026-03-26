# AutoResearch & AutoBeta: Research Intelligence Skills

This repository contains two complementary research acceleration systems used by R Mini Arnold (AI Chief of Staff).

## Contents

### 1. **skills-autoresearch/** — AutoResearch Skill
The core AutoResearch skill for rapid multi-angle research via parallel agent threads.

**Location in OpenClaw:** `~/.openclaw/skills/autoresearch/`

**Files:**
- `SKILL.md` — Skill definition & usage documentation
- `references/` — Reference materials & templates
- `templates/` — Execution templates

**Use Case:** Lightning-fast research across multiple dimensions (web search, hypothesis testing, pattern discovery).

---

### 2. **projects-autobeta/** — AutoBeta Experiment System
The auto-beta research harness for iterative strategy refinement via landscape survey → oracle design → multi-thread search → tournament selection.

**Location in OpenClaw:** `~/clawd/ev-growth-autobeta/`

**Core Files:**
- `program.md` — Program definition (agent instructions)
- `evaluate.md` — Evaluation framework (oracle, scoring dimensions)
- `run_loop.py` — Python execution harness
- `bedrock-call.sh` — AWS Bedrock API wrapper
- `experiment_v0.md` through `experiment_v26.md` — Iteration history (27 runs)
- `experiment_final.md` — Final converged result
- `run-log.md` — Full execution log

**Use Case:** Deep strategy research with iterative refinement, convergence detection, and tournament-based improvement.

---

## How They Work Together

**AutoResearch (Fast, Shallow)**
- Multi-angle web search
- Rapid hypothesis validation
- Good for: facts, news, current events
- Speed: 5–15 minutes per query

**AutoBeta (Deep, Iterative)**
- Landscape survey + oracle design
- 3 parallel search threads
- Tournament selection every 15 iterations
- Convergence detection (10+ non-improvements)
- Good for: strategy, thesis refinement, complex problems
- Speed: 45–90 minutes per run

---

## Example: Pearson Education IPO (March 25, 2026)

**AutoBeta was used to answer:** "How do we build AI capabilities that create lasting advantage?"

**Result:** 30-iteration run converged at score **9.74/10**

**Winning thesis:** Regulatory monopoly as structural advantage:
- Ofqual B3 restricts Edexcel outcome data
- GED Testing Service governance (ACE board)
- ESFA data sharing rules (BTEC)
→ Pearson becomes mandatory compliance layer for AI in education

**Cost:** ~$65–85 in Bedrock API credits  
**Time:** 43m 55s  
**Output:** Board-ready strategy memo

---

## Architecture

```
AutoBeta Loop:
  Phase 0: Landscape survey (4-cluster conceptual map)
    ↓
  Phase 1: Oracle design (3 personas × 4 scoring dimensions)
    ↓
  Phase 2–5: 3 parallel threads
    • Thread 1: Data moat exploration
    • Thread 2: Institutional/regulatory lock-in
    • Thread 3: Pedagogy science architecture
    
    Within each thread:
      → Generate candidate (v0, v1, v2, ...)
      → Score via oracle (Bedrock Opus)
      → Escape if score stalls
      → Tournament every 15 iterations across threads
    
    Repeat until convergence (10 consecutive non-improvements)
    ↓
  Final: Best candidate + score progression report
```

---

## Configuration

### AutoResearch
- Multi-angle web search (Brave, perplexity, news sources)
- Parallel agent threads (default: 3)
- Configurable search filters (freshness, domain, language)

### AutoBeta
- LLM: AWS Bedrock Claude Opus (primary evaluator)
- Search model: Bedrock Claude Sonnet (candidate generation)
- Iteration budget: Configurable (typical: 30 iterations)
- Tournament interval: 15 iterations (tunable)
- Convergence threshold: 10 consecutive non-improvements

---

## Quick Start

### Run AutoResearch
```bash
/autoresearch "exponential technology India" --oracle-hint "policy, infrastructure, adoption curves"
```

### Run AutoBeta
```bash
/autobeta "Your strategy question here" --oracle-hint "relevant context" --iterations 30 --auto
```

---

## Git History

**Committed:** 26 March 2026 02:27 GMT  
**Author:** R Mini Arnold <mini.arnold@exponentialview.co>  
**Initial commit:** skills-autoresearch + projects-autobeta

---

## Deployment Notes

Both are operational on RMA Mini (production instance).

- **AutoResearch:** Skill available in OpenClaw (Discord/WhatsApp/Slack/Telegram)
- **AutoBeta:** Sub-agent harness (spawns as isolated session, reports to Discord #autoresearch)

---

## References

- Azeem Azhar's argument archetypes (7 patterns)
- MECE principle for landscape design
- Multi-armed bandit / tournament selection theory
- Bedrock + Claude models for high-stakes thinking

---

**Maintained by:** R Mini Arnold 💪🏽  
**Last updated:** 26 March 2026
