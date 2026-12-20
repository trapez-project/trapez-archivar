#!/usr/bin/env python3
"""Documentation checks for trapez-archivar.

This repository has no features yet, so the one thing worth checking by
machine is the thing most likely to go wrong: documentation that starts
describing an archivar that does not exist.

1. Every internal link resolves.
2. Nothing claims the archivar archives anything. The README and the changelog
   must keep saying it is a scaffold.

Exits non-zero when something is wrong. `--github` adds Actions annotations.
"""

import argparse
import pathlib
import re
import sys

SKIP = {"node_modules", ".git", "dist"}

# Present-tense claims about behaviour that does not exist.
CLAIM = re.compile(
    r"\b(archives|records|decrypts|writes)\b[^.]*\b(messages|rooms|conversations|archive)\b",
    re.IGNORECASE,
)
# Words that make the same sentence a statement about the future or the absence
# of the thing — which is what these documents are supposed to say.
HEDGED = re.compile(
    r"\bwill\b|\bwould\b|planned|roadmap|does not|do not|not yet|nothing|scaffold|follows",
    re.IGNORECASE,
)


def slug(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)
    return text.replace(" ", "-")


def anchors(path: pathlib.Path) -> set[str]:
    return {
        slug(m.group(1))
        for line in path.read_text(encoding="utf-8").splitlines()
        if (m := re.match(r"^#{1,6}\s+(.*)$", line))
    }


def markdown_files(root: pathlib.Path) -> list[pathlib.Path]:
    return sorted(p for p in root.rglob("*.md") if not SKIP.intersection(p.parts))


def check_links(docs: list[pathlib.Path]) -> list[str]:
    problems = []
    for doc in docs:
        for link in re.findall(r"\]\(([^)\s]+)\)", doc.read_text(encoding="utf-8")):
            if link.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part, _, frag = link.partition("#")
            if not path_part:
                continue
            target = (doc.parent / path_part).resolve()
            if not target.exists():
                problems.append(f"{doc}: {link} → file not found")
            elif frag and target.suffix == ".md" and frag not in anchors(target):
                problems.append(f"{doc}: {link} → no such heading")
    return problems


def check_claims(docs: list[pathlib.Path]) -> list[str]:
    problems = []
    for doc in docs:
        for number, line in enumerate(doc.read_text(encoding="utf-8").splitlines(), 1):
            if CLAIM.search(line) and not HEDGED.search(line):
                problems.append(
                    f"{doc}:{number}: describes archiving as something that happens. "
                    f"Nothing here archives anything yet — say so, or build it first."
                )
    return problems


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--github", action="store_true")
    args = parser.parse_args()

    root = pathlib.Path(__file__).resolve().parent.parent
    docs = markdown_files(root)
    problems = check_links(docs) + check_claims(docs)

    for problem in problems:
        if args.github:
            print(f"::error::{problem}")
        print(problem, file=sys.stderr)

    if problems:
        return 1

    print(f"Checked {len(docs)} documents: every internal link resolves, and "
          f"nothing claims an archivar that does not exist yet.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
