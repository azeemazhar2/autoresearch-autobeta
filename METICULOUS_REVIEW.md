# Meticulous Pre-Publish Review

Repository reviewed: `autoresearch` / `autobeta` skills repo  
Scope: all files currently present in the repository root and skill subdirectories  
Method: line-by-line inspection, `rg` searches, Ruby YAML parsing, path existence checks, file diffs, and attempted `curl -sI --max-time 5` URL probes

## 1. Naming Consistency

- 🔴 BLOCKER  
  File + line: `REVIEW_REPORT.md:31`  
  Current text: `normalized the public skill name from \`auto-beta\` to \`autobeta\``  
  What's wrong: The repository still contains the deprecated `auto-beta` variant. That directly violates the requirement that the public name and invocation be fully consistent across all files.  
  Recommended fix: Remove `REVIEW_REPORT.md` from the public repo, or scrub all historical references to `auto-beta`.

- 🔴 BLOCKER  
  File + line: `REVIEW_REPORT.md:32`  
  Current text: `updated the invocation from \`/auto-beta\` to \`/autobeta\``  
  What's wrong: Same issue for the command form. A public release should not contain stale command history showing the wrong invocation.  
  Recommended fix: Remove the review artifact or rewrite it so only the canonical `/autobeta` form remains.

- 🔴 BLOCKER  
  File + line: `REVIEW_REPORT.md:33`  
  Current text: `updated the convergence example command from \`/auto-beta\` to \`/autobeta\``  
  What's wrong: Same stale deprecated command leak.  
  Recommended fix: Remove the review artifact or normalize it fully.

- 🟡 WARNING  
  File + line: `skills-autobeta/SKILL.md:2` and `skills-autobeta/SKILL.md:15`  
  Current text: `name: autobeta` and `# AutoBeta Skill`  
  What's wrong: The repo uses both a machine name (`autobeta`) and a display name (`AutoBeta`) without stating that convention anywhere. That makes naming look inconsistent rather than intentionally dual-form.  
  Recommended fix: Add a short convention note such as "canonical invocation/name: `autobeta`; display title: AutoBeta", or normalize to one form everywhere except commands.

- 🟡 WARNING  
  File + line: `skills-autoresearch/SKILL.md:2`, `skills-autoresearch/SKILL.md:14`, `README.md:1`  
  Current text: `name: autoresearch`, `# Autoresearch Skill`, `# AutoResearch & AutoBeta: AI Research Skill Definitions`  
  What's wrong: Three forms are in play for the same skill family: `autoresearch`, `Autoresearch`, and `AutoResearch`. There is no documented rule explaining when each is expected.  
  Recommended fix: Pick one display style for prose headings (`AutoResearch` or `Autoresearch`) and document the canonical command form separately as `autoresearch`.

- ✅ No invocation-command mismatches were found in the published skill docs themselves: `README.md`, `skills-autoresearch/SKILL.md`, and `skills-autobeta/SKILL.md` consistently use `/autoresearch` and `/autobeta`.

## 2. Cross-References Between Files

- 🟡 WARNING  
  File + line: `README.md:27`  
  Current text: ``- `SKILL.md` — Complete skill definition, usage guide, triggers, examples``  
  What's wrong: As written, this reads like a concrete file reference, but there is no repo-root `SKILL.md`. The real path is `skills-autoresearch/SKILL.md`.  
  Recommended fix: Use fully qualified repo-relative paths in the README.

- 🟡 WARNING  
  File + line: `README.md:28`  
  Current text: ``- `references/` — Background materials (oracle design, personas)``  
  What's wrong: There is no repo-root `references/` directory. The actual path is `skills-autoresearch/references/`.  
  Recommended fix: Qualify the path explicitly.

- 🟡 WARNING  
  File + line: `README.md:29`  
  Current text: ``- `templates/` — Execution templates for the iteration loop``  
  What's wrong: There is no repo-root `templates/` directory. The actual path is `skills-autoresearch/templates/`.  
  Recommended fix: Qualify the path explicitly.

- 🟡 WARNING  
  File + line: `README.md:44`  
  Current text: ``- `SKILL.md` — Complete skill definition, invocation syntax, configuration``  
  What's wrong: Same problem for the autobeta section; there is no repo-root `SKILL.md`.  
  Recommended fix: Change to `skills-autobeta/SKILL.md`.

- 🟡 WARNING  
  File + line: `README.md:45`  
  Current text: ``- `references/` — Background materials (oracle design, evaluation frameworks)``  
  What's wrong: Same unqualified-path problem. There is no repo-root `references/`.  
  Recommended fix: Change to `skills-autobeta/references/`.

- 🟡 WARNING  
  File + line: `README.md:213`  
  Current text: `Then explore the oracle design guide (\`references/oracle-design.md\`)`  
  What's wrong: This path does not exist from the repo root. The real files are `skills-autoresearch/references/oracle-design.md` and `skills-autobeta/references/oracle-design.md`.  
  Recommended fix: Point to the real repo-relative path, or explicitly say which copy is canonical.

- ✅ Verified: `skills-autobeta/SKILL.md:233` correctly references `../skills-autoresearch/templates/`, and that directory exists.

- ✅ Verified: all file references in the SKILL reference sections resolve correctly:
  `skills-autoresearch/SKILL.md:185-189` and `skills-autobeta/SKILL.md:231-233`.

## 3. Template Consistency

- 🔴 BLOCKER  
  File + line: `skills-autoresearch/templates/program.md.tmpl:40`  
  Current text: `Single metric: geometric mean of dimension scores across personas.`  
  What's wrong: This contradicts both the evaluator template and both oracle-design docs. The documented scoring rule elsewhere is geometric mean per persona, then arithmetic mean across personas. The current sentence is mathematically different and misleading.  
  Recommended fix: Rewrite this line to match the actual rule, for example: "Single metric: geometric mean across dimensions for each persona, then arithmetic mean across personas."

- 🟡 WARNING  
  File + line: `skills-autoresearch/SKILL.md:187`, `skills-autoresearch/SKILL.md:188`, `skills-autoresearch/SKILL.md:189`  
  Current text: `parameterised program template`, `parameterised evaluate template`, `starting state template`  
  What's wrong: The templates use a substantial placeholder contract (`{{TASK_SLUG}}`, `{{DATE}}`, `{{EXPERIMENT_LABEL}}`, etc.), but `SKILL.md` never documents which variables must be provided when rendering them. That makes the template interface underspecified.  
  Recommended fix: Add a short "Template variables" section listing the required placeholders and their meanings.

- ✅ No placeholder-name typos were found across `program.md.tmpl`, `evaluate.md.tmpl`, and `experiment_v0.md.tmpl`.

## 4. Content Consistency

- 🔴 BLOCKER  
  File + line: `README.md:234`, `skills-autobeta/SKILL.md:238`, `skills-autobeta/SKILL.md:242`  
  Current text: `**Status:** Active production skills`, `This skill is in beta.`, `Stable production skill: \`autoresearch\``  
  What's wrong: The README claims both skills are production-ready, while the autobeta skill file explicitly says autobeta is still in beta and that autoresearch is the stable production skill. Those cannot both be true.  
  Recommended fix: Decide the actual release status and align the README and `skills-autobeta/SKILL.md`.

- 🟡 WARNING  
  File + line: `README.md:14`, `README.md:172`, `skills-autobeta/SKILL.md:11`, `skills-autobeta/SKILL.md:21`, `skills-autobeta/SKILL.md:69`  
  Current text: `~$12–25 per run`, `~$12–20`, `~$15–25/run`, `~$15–25/run`, `~$15–25 for 30-iteration run`  
  What's wrong: AutoBeta cost estimates disagree across the repo. The top-level comparison table, example run, YAML description, body copy, and harness config do not align.  
  Recommended fix: Pick one baseline estimate and one example-run estimate, then use those consistently everywhere.

- 🟡 WARNING  
  File + line: `README.md:45`  
  Current text: ``- `references/` — Background materials (oracle design, evaluation frameworks)``  
  What's wrong: The actual files under `skills-autobeta/references/` are `oracle-design.md` and `personas.md`. There is no evaluation-framework document.  
  Recommended fix: Change the description to match the real contents.

- 🟡 WARNING  
  File + line: `README.md:54`  
  Current text: `Returns board-ready memo + score progression + iteration history`  
  What's wrong: The autobeta SKILL file's convergence output does not specify a board-ready memo. It specifies best candidate, score history, thread scores, winning mechanisms, discarded directions, files, cost, and run log.  
  Recommended fix: Either add the memo requirement to `skills-autobeta/SKILL.md` or remove this claim from the README.

- 🟡 WARNING  
  File + line: `README.md:154`  
  Current text: `- \`iterations\`: typical 20–50 (user-configurable)`  
  What's wrong: This range appears only in the README. The autobeta SKILL file does not state a typical iteration range; it only mentions a 30-iteration cost example.  
  Recommended fix: Add the same range to `skills-autobeta/SKILL.md` if it is intentional, or remove it from the README.

- 🟡 WARNING  
  File + line: `skills-autoresearch/references/oracle-design.md:34`, `skills-autobeta/references/oracle-design.md:34`  
  Current text: `Best for: product names, essay titles, positioning lines.` versus `Best for: book titles, product names, essay titles, positioning lines.`  
  What's wrong: The two oracle-design references are not identical. This is the only substantive content divergence found between them. If they are meant to match, one file is missing `book titles`.  
  Recommended fix: Decide which wording is canonical and synchronize both files.

- ✅ Verified: `skills-autoresearch/references/personas.md` and `skills-autobeta/references/personas.md` are identical.

## 5. YAML Frontmatter

- ✅ Ruby `YAML.safe_load` successfully parsed the frontmatter in both `skills-autoresearch/SKILL.md` and `skills-autobeta/SKILL.md`.

- ✅ The `name` fields match the invocation commands:
  `name: autoresearch` ↔ `/autoresearch`  
  `name: autobeta` ↔ `/autobeta`

- 🟢 MINOR  
  File + line: `skills-autobeta/SKILL.md:3-12`  
  Current text: frontmatter description omits the beta/release-status caveat that appears later in the body.  
  What's wrong: The description is not false, but it is incomplete relative to the actual release status described later in the file.  
  Recommended fix: If beta status is important for routing or publishing, mention it briefly in the description.

## 6. Internal / Private References

- 🔴 BLOCKER  
  File + line: `README.md:168`  
  Current text: `"How do we build AI capabilities that create lasting advantage for Exponential View?"`  
  What's wrong: This is an explicit remaining mention of `Exponential View`. For a public-facing, reusable skills repo, that reads like leftover internal example content.  
  Recommended fix: Replace the example with a neutral public-company or generic strategy prompt.

- 🔴 BLOCKER  
  File + line: `REVIEW_TASK.md:3`, `REVIEW_TASK.md:50`, `REVIEW_TASK.md:53`  
  Current text: `This is an OpenClaw skills/prompts repo`, `commit with message`, `openclaw system event --text "Codex autobeta review complete — report ready in /tmp/tmp.FqtMVU2zEs/REVIEW_REPORT.md" --mode now`  
  What's wrong: This file is a private review workflow artifact. It leaks internal tool naming (`OpenClaw`), review instructions, and a machine-specific temp path. It should not be present in a public release.  
  Recommended fix: Remove `REVIEW_TASK.md` from the public repo.

- 🔴 BLOCKER  
  File + line: `REVIEW_REPORT.md:1-47`  
  Current text: full prior internal review report, including historical fixes and path references  
  What's wrong: This is another private review artifact. It exposes internal editorial process, historical defects, temp-path references, and deprecated names like `auto-beta`.  
  Recommended fix: Remove `REVIEW_REPORT.md` from the public repo.

- 🟡 WARNING  
  File + line: `README.md:228`, `LICENSE:3`  
  Current text: `**Exponential View**`, `Copyright (c) 2026 Exponential View`  
  What's wrong: These are still explicit `Exponential View` mentions. They may be intentional attribution, but if the goal is a vendor-neutral public artifact, they break that neutrality.  
  Recommended fix: Keep them only if intentional branding/licensing is desired; otherwise replace with the public maintainer/org name that should appear.

- ✅ No remaining mentions were found for:
  `ev-personas`, `bedrock`, `opus-bedrock`, `sonnet-bedrock`, `haiku-bedrock`, `Discord channel`, `WhatsApp`, specific channel IDs, or employee names.

## 7. Broken Links & References

- 🟡 WARNING  
  File + line: `README.md:5`  
  Current text: `https://x.com/karpathy/status/1886192184808149383`  
  What's wrong: Reachability could not be verified from this environment. The required probe `curl -sI --max-time 5` returned exit code `6`, so the check is unresolved. Because network access is restricted here, this is a verification gap rather than confirmed link breakage.  
  Recommended fix: Re-run the URL check from a network-enabled environment before release.

- 🟢 MINOR  
  File + line: `LICENSE:7`  
  Current text: `http://creativecommons.org/licenses/by/4.0/`  
  What's wrong: The license file mixes `http://` and `https://` references to the same site (`https://creativecommons.org/licenses/by/4.0/legalcode` appears later). The insecure URL is unnecessary.  
  Recommended fix: Normalize the line-7 URL to HTTPS.

- ✅ Verified: `skills-autobeta/SKILL.md` correctly references `../skills-autoresearch/templates/`, and that directory exists.

## 8. Formatting & Polish

- 🟡 WARNING  
  File + line: `skills-autobeta/SKILL.md:120-121`  
  Current text: `### Route result` immediately followed by `### G1 cluster assignment + gate threshold (uses survey_result)`  
  What's wrong: `### Route result` is an empty heading. The next heading appears to contain the actual content, which makes the structure look malformed.  
  Recommended fix: Either add body content under `### Route result` or merge the two headings.

- 🟢 MINOR  
  File + line: `skills-autobeta/SKILL.md:207`  
  Current text: `2. ...`  
  What's wrong: This is unfinished placeholder text in the public-facing convergence report example.  
  Recommended fix: Replace it with a real example line or remove the numbered list.

- 🟢 MINOR  
  File + line: `README.md:135`  
  Current text: `- Generate candidates (v0, v1, v2...)`  
  What's wrong: This reads slightly unfinished/pseudo-placeholder because of the trailing ellipsis. It is not broken, but it is less polished than the rest of the document.  
  Recommended fix: Change to `v0, v1, v2, ...` or rewrite as `Generate successive candidates`.

- ✅ README table formatting appears structurally valid.

- ✅ No duplicate sections were found.

## 9. Logical Consistency

- 🟡 WARNING  
  File + line: `README.md:140`, `skills-autobeta/SKILL.md:193`  
  Current text: `10+ non-improvements across ALL threads = stop` versus `10 consecutive non-improvements across ALL threads`  
  What's wrong: The README says `10+`, while the SKILL file says exactly `10 consecutive`. That is a real behavioral difference, not just wording drift.  
  Recommended fix: Align the README to the exact stop rule used in `skills-autobeta/SKILL.md`.

- 🟡 WARNING  
  File + line: `README.md:53`, `skills-autobeta/SKILL.md:193`  
  Current text: `Converges on best strategy when improvement stalls across all threads` versus `10 consecutive non-improvements across ALL threads (not just one) — global convergence`  
  What's wrong: The README gives a vague convergence condition, while the skill file gives a precise one. Public docs should not soften the actual rule into hand-wavy prose.  
  Recommended fix: Replace the README wording with the exact criterion.

- ✅ Verified: autobeta is meaningfully differentiated from autoresearch in the skill files.

- ✅ No "one week" convergence claims were found.

## Verdict

Not ready for public release.

Counts:
- 🔴 BLOCKER: 8
- 🟡 WARNING: 14
- 🟢 MINOR: 5

Highest-priority fixes before publish:
1. Remove the private review artifacts: `REVIEW_TASK.md` and `REVIEW_REPORT.md`.
2. Fix the scoring-rule contradiction in `skills-autoresearch/templates/program.md.tmpl:40`.
3. Resolve the autobeta release-status contradiction between `README.md` and `skills-autobeta/SKILL.md`.
4. Remove or replace the remaining internal `Exponential View` example content.
5. Clean up README path references so every referenced file path actually exists from the repo root.
