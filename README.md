# sunggat-skills

Agent skills compatible with Claude Code, Codex, Cursor, and Antigravity.

## Quick install

Install `skeptic`:

```bash
npx skills add sunggatalimbetov/sunggat-skills --skill skeptic
```

Install all skills in this repository:

```bash
npx skills add sunggatalimbetov/sunggat-skills
```

Manual install for Claude Code:

```bash
cp -r skills/skeptic ~/.claude/skills/
```

## Skills

| Skill | Description |
| ---- | ---- |
| [`skeptic`](skills/skeptic/SKILL.md) | Adversarial red-team audit and interactive skeptical grill for codebases, papers, plans, and product ideas. |
| [`cv-writing`](skills/cv-writing/SKILL.md) | Guidance for writing or reviewing a software engineering CV or resume for US or European roles, based on recruiter feedback and current hiring practices. |

Helper scripts live in [`tools/`](tools/), starting with [`tools/ai-tell-lint.py`](tools/ai-tell-lint.py) for flagging LLM writing tells in outbound text. Trigger and behavioral evaluation cases for `skeptic` live in [`evals/skeptic/evals.json`](evals/skeptic/evals.json).

## Featured skill: `skeptic`

`skeptic` is a falsification-first review workflow built for auditing technical work and interrogating live proposals. Its entry point lives in [`skills/skeptic/SKILL.md`](skills/skeptic/SKILL.md), while mode-specific protocols live in [`skills/skeptic/references/audit-mode.md`](skills/skeptic/references/audit-mode.md) and [`skills/skeptic/references/grill-mode.md`](skills/skeptic/references/grill-mode.md) so each run loads only the branch it needs.

### Origin

An early version of this prompt ran against my football analytics repository, which implemented a Sinkhorn optimal-transport model for defensive marking. In a single read-only pass, the review constructed a one-line geometric baseline that beat the full Sinkhorn model and surfaced four fatal flaws before I invested another week into tuning it. That workflow became [`skills/skeptic/SKILL.md`](skills/skeptic/SKILL.md).

### Core mechanics

First, the agent assembles a three-lens adversarial panel matched to the domain, covering a Pragmatist, a Builder or Maintainer, and a Methodologist, so each objection reflects a distinct operational or analytical perspective.

Second, all inspection runs in read-only mode. Target files remain untouched, every load-bearing claim must trace to a specific file line, command output, dataset check, or primary external source, and unverified numbers are flagged immediately.

Third, the review applies the honest rival test by building or checking the simplest common-sense baseline, whether that is a one-line heuristic, an existing tool, a manual workflow, or doing nothing. Any complex method that barely improves on or loses to that baseline is called out directly.

### Mode A and Mode B

| | Mode A: Red-Team Audit | Mode B: Skeptical Grill |
| ---- | ---- | ---- |
| Use on | Existing repository, document, analysis, or locked plan | Live idea, pitch, or open design |
| Format | One severity-ranked report | Interactive round-by-round interrogation with one to three attacks per round |
| Output | Verdict of `holds`, `weakened`, or `broken`, followed by Fatal Flaws, Major Concerns, a 30-day Pre-Mortem, Minor Polish, and minimum moves to reach `holds` | Numbered attacks paired with a falsifiable `Prove or pivot` question until every fatal assumption has explicit kill criteria or is cut |
| Completion bar | Every load-bearing claim is checked against primary evidence and at least one honest rival is tested | Every fatal assumption is dropped, reframed, or backed by concrete evidence |

### Example audit output

Before running `skeptic`, the analytics repository had passing tests, clean plots, and a Sinkhorn optimal-transport formulation that looked sound on inspection. After one read-only Mode A pass, the report returned findings in this shape:

```text
Verdict: broken

Fatal Flaws:
1. Methodologist: the honest rival beats the core model because a one-line nearest-geometry baseline outperforms the Sinkhorn solver on the repository's own evaluation split.
2. Methodologist: validation is circular because the evaluation metrics reuse assumptions embedded in the cost matrix, as seen in the evaluation module.

Concrete Next Moves:
1. Drop the Sinkhorn framing and pivot to a calibrated physical lower bound tested against held-out matches and explicit simple baselines.
```

That single audit ended a dead-end formulation and pointed directly to a simpler, falsifiable physics model.

## License

[MIT](LICENSE)
