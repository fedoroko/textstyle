"""Mechanical checks for Markdown that people and agents read.

Usage: python3 lint.py <file or directory>...

Reports marker words outside quotes, long sentences, broken relative links and anchors, and sentences repeated
across files. Every finding is a prompt to look, not an error, except broken links: those make the
exit code 1.
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

MARKERS = re.compile(
    r"\b(never|do not|don't|instead of|rather than|now|currently|no longer|anymore|previously|"
    r"planned|deferred|legacy|not implemented|yet)\b|\b(MUST|NEVER|IMPORTANT|CRITICAL)\b",
    re.IGNORECASE,
)
UPPER_ONLY = {"MUST", "NEVER", "IMPORTANT", "CRITICAL"}
LONG_SENTENCE = 30
DUPLICATE_MIN_WORDS = 8
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]*)\)")


def md_files(args):
    for arg in args:
        path = Path(arg)
        if path.is_dir():
            yield from sorted(p for p in path.rglob("*.md") if ".git" not in p.parts)
        elif path.suffix == ".md":
            yield path


def prose_lines(text):
    """Yield (line number, line) outside frontmatter and fenced code, with inline code blanked."""
    lines = text.split("\n")
    start = 0
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                start = i + 1
                break
    fenced = False
    for number, line in enumerate(lines[start:], start + 1):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if not fenced:
            yield number, re.sub(r"`[^`]*`", "CODE", line)


def blocks(lines):
    """Group prose lines into paragraphs and list items: (first line number, joined text)."""
    current, first = [], None
    for number, line in lines:
        stripped = line.strip()
        item = re.match(r"^(\s*)([-*]|\d+\.)\s+", line)
        if not stripped or stripped.startswith(("#", "|")) or item:
            if current:
                yield first, " ".join(current)
            current, first = [], None
            if item:
                current, first = [line[item.end():].strip()], number
            continue
        if not current:
            first = number
        current.append(stripped.lstrip("> "))
    if current:
        yield first, " ".join(current)


def sentences(text):
    return [s for s in re.split(r"(?<=[.!?])\s+", text) if s]


def slug(heading):
    heading = re.sub(r"`", "", heading.strip().lower())
    return re.sub(r"[^\w\- ]", "", heading).replace(" ", "-")


def anchors(path, cache={}):
    if path not in cache:
        text = path.read_text(encoding="utf-8")
        cache[path] = {slug(h) for h in re.findall(r"^#{1,6} (.+)$", text, re.M)}
    return cache[path]


def check(paths):
    findings = defaultdict(list)
    broken = 0
    seen = defaultdict(set)
    for path in paths:
        text = path.read_text(encoding="utf-8")
        lines = list(prose_lines(text))
        for number, line in lines:
            unquoted = re.sub(r'"[^"]*"|“[^”]*”|«[^»]*»', "QUOTE", line)
            for match in MARKERS.finditer(unquoted):
                word = match.group(0)
                if match.group(2) and word not in UPPER_ONLY:
                    continue
                findings[path].append((number, "marker", f"{word!r}: {line.strip()[:90]}"))
            for match in LINK.finditer(line):
                target = match.group(1)
                if not target or re.match(r"^[a-z]+:", target):
                    continue
                file_part, _, anchor = target.partition("#")
                linked = (path.parent / file_part).resolve() if file_part else path.resolve()
                if not linked.exists():
                    findings[path].append((number, "link", f"missing file: {target}"))
                    broken += 1
                elif anchor and linked.suffix == ".md" and anchor not in anchors(linked):
                    findings[path].append((number, "link", f"missing anchor: {target}"))
                    broken += 1
        for number, block in blocks(lines):
            for sentence in sentences(block):
                words = [w for w in sentence.split() if w != "CODE"]
                if len(words) > LONG_SENTENCE:
                    findings[path].append((number, "long", f"{len(words)} words: {sentence[:90]}…"))
                if len(words) >= DUPLICATE_MIN_WORDS:
                    key = " ".join(re.sub(r"[^\w ]", "", sentence.lower()).split())
                    seen[key].add((path, number))
    for key, places in seen.items():
        if len({p for p, _ in places}) > 1:
            for path, number in places:
                where = ", ".join(f"{p}:{n}" for p, n in sorted(places) if (p, n) != (path, number))
                findings[path].append((number, "duplicate", f"also in {where}"))
    return findings, broken


def main():
    paths = list(md_files(sys.argv[1:]))
    if not paths:
        sys.exit("usage: python3 lint.py <file or directory>...")
    findings, broken = check(paths)
    for path in paths:
        for number, kind, message in sorted(findings.get(path, [])):
            print(f"{path}:{number}: {kind}: {message}")
    total = sum(len(v) for v in findings.values())
    print(f"{len(paths)} files, {total} findings, {broken} broken links")
    sys.exit(1 if broken else 0)


if __name__ == "__main__":
    main()
