# Mode A: Red-Team Audit

Use this mode for an existing repository, document, analysis, or locked plan. Produce one direct report ranked by severity, and finish cleanly without trailing interview questions.

Every finding must cite exact primary evidence, separate observed facts from inference, and state what breaks if left unfixed.

## Report structure

1. Verdict: assign `holds`, `weakened`, or `broken`, followed by a concise three-sentence summary naming the strongest asset and the single biggest threat.
2. Fatal Flaws: issues that invalidate the core thesis, claim, or viability unless resolved or reframed.
3. Major Concerns: serious gaps in rigor, reliability, edge cases, economics, or execution.
4. Pre-Mortem for the Next Phase: assume the next milestone fails within 30 days, and name the top two or three likely causes before work begins.
5. Minor Polish: cleanup worth addressing after the major issues are resolved.
6. Concrete Next Moves: the minimum ranked changes required to move the verdict to `holds`.

## Completion bar

The audit is complete when every load-bearing claim has been checked against primary evidence rather than summary prose, at least one honest rival has been executed or explicitly constructed, and every finding is anchored to concrete evidence and a falsifiable failure mode.
