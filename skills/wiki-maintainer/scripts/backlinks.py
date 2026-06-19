#!/usr/bin/env python3
"""Detect (and optionally fix) asymmetric backlinks in '## Related' sections.

If article A's '## Related' links to B, then B's '## Related' should link to A.
With --fix, the missing reciprocal link is appended to the target's Related
section (a '## Related' section is created if absent).

Usage:
  python3 backlinks.py --wiki ./wiki          # report only
  python3 backlinks.py --wiki ./wiki --fix    # repair
"""
import argparse, os, re

META = {"index", "inbox", "log", "about", "voice", "sessions", "recommendations"}
LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]")
REL_RE = re.compile(r"^##\s+Related\s*$(.*?)(?=^##\s|\Z)", re.M | re.S)


def slug(p):
    return os.path.splitext(os.path.basename(p))[0]


def related(text):
    out = set()
    for m in REL_RE.finditer(text):
        out.update(LINK_RE.findall(m.group(1)))
    return out


def add_related(text, target):
    line = f"- [[{target}]]\n"
    m = REL_RE.search(text)
    if m:
        insert = m.end(1)
        return text[:insert] + line + text[insert:]
    sep = "" if text.endswith("\n") else "\n"
    return text + f"{sep}\n## Related\n\n{line}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--wiki", default="./wiki")
    ap.add_argument("--fix", action="store_true")
    args = ap.parse_args()

    paths = {slug(os.path.join(args.wiki, f)): os.path.join(args.wiki, f)
             for f in os.listdir(args.wiki)
             if f.endswith(".md") and slug(f) not in META}
    texts = {s: open(p, encoding="utf-8").read() for s, p in paths.items()}
    rel = {s: related(t) for s, t in texts.items()}

    fixes = 0
    for s, targets in list(rel.items()):
        for t in targets:
            if t in rel and s not in rel[t]:
                if args.fix:
                    texts[t] = add_related(texts[t], s)
                    rel[t].add(s)
                    open(paths[t], "w", encoding="utf-8").write(texts[t])
                    print(f"fixed: added [[{s}]] to {t}.md")
                else:
                    print(f"asymmetric: {s} -> {t} (no return link)")
                fixes += 1

    print(f"\n{'Repaired' if args.fix else 'Found'} {fixes} asymmetric link(s).")


if __name__ == "__main__":
    main()
