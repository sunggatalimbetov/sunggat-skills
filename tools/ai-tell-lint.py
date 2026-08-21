#!/usr/bin/env python3
"""Lint text for AI-writing tells. Usage: ai-tell-lint.py <file> (or pipe via stdin).

Flags the patterns recruiters and AI detectors key on. Exit code 1 if any
high-severity tell is found, 0 otherwise.
"""
import re
import sys
import statistics

HIGH = {
    "em-dash": r"—|(?<!-)---(?!-)",
    "not-just-but": r"(?i)\b(?:isn't|is not|not) just\b.{0,60}\b(?:but|it's|it is)\b",
    "delve": r"(?i)\bdelv(?:e|ing|es)\b",
    "tapestry/testament": r"(?i)\b(?:tapestry|testament to)\b",
    "in-today's-landscape": r"(?i)\bin today's\b|\blandscape\b",
    "game-changer": r"(?i)\bgame.?chang|revolutioniz",
}
MEDIUM = {
    "leverage": r"(?i)\bleverag(?:e|ing|es|ed)\b",
    "seamless": r"(?i)\bseamless(?:ly)?\b",
    "robust": r"(?i)\brobust\b",
    "cutting-edge": r"(?i)\bcutting.?edge\b|\bstate.?of.?the.?art\b",
    "furthermore/moreover": r"(?i)\b(?:furthermore|moreover|additionally,)\b",
    "passionate": r"(?i)\bpassionate\b|\bresults.?driven\b|\bdetail.?oriented\b",
    "underscore/pivotal": r"(?i)\bunderscor(?:e|es|ing)\b|\bpivotal\b|\bcrucial\b",
    "foster/empower": r"(?i)\bfoster(?:s|ing)?\b|\bempower(?:s|ing|ed)?\b",
    "elevate/unlock": r"(?i)\belevat(?:e|es|ing)\b|\bunlock(?:s|ing)?\b",
    "excellence/journey": r"(?i)\bexcellence\b|\bjourney\b",
}


def lint(text):
    findings = []
    for name, pat in HIGH.items():
        for m in re.finditer(pat, text):
            findings.append(("HIGH", name, snippet(text, m)))
    for name, pat in MEDIUM.items():
        for m in re.finditer(pat, text):
            findings.append(("MED", name, snippet(text, m)))

    # Rule-of-three density: "x, y, and z" is fine occasionally; 3+ per 500 words reads generated
    words = len(text.split())
    triads = len(re.findall(r"\w+, \w+,? and \w+", text))
    if words and triads / (words / 500 or 1) >= 3:
        findings.append(("MED", "rule-of-three-density", f"{triads} triads in {words} words"))

    # Sentence-length uniformity: humans vary; stdev < 4 words over 5+ sentences is suspicious
    sents = [s for s in re.split(r"[.!?]+\s", text) if len(s.split()) > 3]
    if len(sents) >= 5:
        lengths = [len(s.split()) for s in sents]
        if statistics.pstdev(lengths) < 4:
            findings.append(("MED", "uniform-rhythm", f"sentence stdev {statistics.pstdev(lengths):.1f} words"))

    return findings


def snippet(text, m):
    s = max(0, m.start() - 25)
    return text[s : m.end() + 25].replace("\n", " ").strip()


def main():
    text = open(sys.argv[1]).read() if len(sys.argv) > 1 else sys.stdin.read()
    findings = lint(text)
    if not findings:
        print("clean: no AI tells found")
        return 0
    for sev, name, ctx in findings:
        print(f"[{sev}] {name}: ...{ctx}...")
    high = sum(1 for f in findings if f[0] == "HIGH")
    print(f"\n{len(findings)} finding(s), {high} high-severity")
    return 1 if high else 0


if __name__ == "__main__":
    sys.exit(main())
