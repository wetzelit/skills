#!/usr/bin/env python3
"""check.py: validate the skills in this repo. Run from anywhere: python3 scripts/check.py

Checks (exit 0 = clean, 1 = at least one error, 2 = could not run):
  1. Every agent-skills/**/SKILL.md has YAML frontmatter with a non-empty `description`
     (max 1024 characters) and a `name` that is lowercase letters, digits and single hyphens
     (max 64 characters) and equals its folder name. If PyYAML is installed the frontmatter
     must also parse as YAML. If PyYAML is missing, a warning is printed and a limited
     fallback parser is used.
  2. Privacy scrub: email addresses (other than GitHub noreply), home-directory
     paths, and month-year dates. Extra words can be listed in an untracked local
     file next to this script; if that file is missing, that part of the check is
     skipped.
  3. Writing rule: the two-word phrase made of "a" and "year" is an error; write "per year".
  4. Warnings only: SKILL.md over 500 lines; all-capital terms of two or more letters that
     the file never explains (spell out every acronym on first use). This acronym scan
     covers every SKILL.md, every other .md file under agent-skills/ (including
     references/), the top-level README.md and CONTRIBUTING.md, and each skill's
     frontmatter description on its own (agent tools often load the description
     alone). A term counts as
     explained if it is a head in a terms or glossary list item ("- TERM:" or
     "- TERM / OTHER:"), or if the file uses "TERM (spelled out)" or "spelled out (TERM)".
     H1-H8, status words, and a short list of document names are allowed.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(ROOT, "agent-skills")
LOCAL_TERMS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scrub-terms.local.txt")
SKIP_LOCAL_REL = os.path.join("scripts", "scrub-terms.local.txt")

# Built-in patterns are generic.
_EMAIL_OK = "users.noreply.github.com"
EMAIL_RE = re.compile(
    r"\b[A-Za-z0-9._%+\-]+@(?!" + re.escape(_EMAIL_OK) + r"\b)[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b"
)
# Home-directory paths only. Leading context stops tilde-prefixed install paths
# from matching.
PATH_RE = re.compile(r"(?:^|[\s(`'\"])(?:/home/|/Users/|[A-Za-z]:\\Users\\)")
MONTH_YEAR_RE = re.compile(
    r"\b(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|"
    r"jul(?:y)?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|"
    r"dec(?:ember)?)\s+\d{4}\b",
    re.I,
)

# The only allowed hits: the MIT copyright line, and attribution lines that
# name the published third-party work by listing its public share address.
ALLOWED_LINE = re.compile(r"^Copyright \(c\) \d{4} .+$")
# The address is joined from parts so this script does not itself contain an email address.
CREDIT_COPYRIGHT_LINES = frozenset({
    "Copyright (c) 2026 Jane Street Group, LLC <" + "opensource-contacts" + "@" + "janestreet.com>",
})
_ATTRIBUTION_MARKERS = (
    "https://x.ai/bot/LfusEYekLTkgno9tTyBA_",
    "Creator by Nature",
    "@creatorxnature",
)
A_YEAR = re.compile(r"\b" + "a" + r"\s+" + "year" + r"\b", re.I)
TEXT_EXT = {".md", ".txt", ".py", ".yml", ".yaml", ".json", ".toml", ""}
SKIP_DIRS = {".git", "__pycache__", "node_modules"}
NAME_OK = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
ACRONYM = re.compile(r"\b(?:[A-Z]{2,}|H[1-8])\b")
# Status words, house-rule labels, and date/timecode stamp parts the skills use on purpose.
ACRONYM_OK = {
    "PASS", "FAIL", "SKIP", "NOT", "RUN", "EAR", "CHECK", "MIT", "TODO", "SKILL",
    "README", "CONTRIBUTING", "CHANGELOG", "LICENSE", "NOTICE",
    "CSF", "KPI", "FAILS",
    "H1", "H2", "H3", "H4", "H5", "H6", "H7", "H8",
    "MM", "DD", "SS",
}

errors, warnings = [], []
_yaml_missing = False
_local_term_res = None  # None = file missing (skip); list = compiled patterns


def err(path, line, msg):
    errors.append(f"{os.path.relpath(path, ROOT)}:{line}: {msg}")


def warn(path, line, msg):
    warnings.append(f"{os.path.relpath(path, ROOT)}:{line}: {msg}")


def load_local_terms():
    """Return compiled patterns, or None if the untracked file is absent."""
    if not os.path.isfile(LOCAL_TERMS_PATH):
        return None
    terms = []
    for raw in open(LOCAL_TERMS_PATH, encoding="utf-8"):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        # A leading ~ makes the match case-insensitive (for phrases).
        # Other lines are case-sensitive whole words, matching the old name list.
        insensitive = line.startswith("~")
        term = line[1:].strip() if insensitive else line
        if not term:
            continue
        terms.append(re.compile(
            r"(?<![A-Za-z0-9])" + re.escape(term) + r"(?![A-Za-z0-9])",
            re.I if insensitive else 0,
        ))
    return terms


def parse_frontmatter(path, text):
    global _yaml_missing
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        err(path, 1, "missing opening --- of the frontmatter")
        return None
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        err(path, 1, "missing closing --- of the frontmatter")
        return None
    block = "\n".join(lines[1:end])
    try:
        import yaml  # optional
        try:
            data = yaml.safe_load(block)
        except Exception as e:  # noqa: BLE001
            err(path, 1, f"frontmatter is not valid YAML: {e}")
            return None
        if not isinstance(data, dict):
            err(path, 1, "frontmatter is not a mapping")
            return None
        return {k: ("" if v is None else str(v)) for k, v in data.items()}
    except ImportError:
        _yaml_missing = True
        data = {}
        for ln in lines[1:end]:
            m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", ln)
            if m:
                v = m.group(2).strip()
                if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                    v = v[1:-1]
                elif ": " in v:
                    err(path, 1, f"unquoted value for {m.group(1)} contains ': '; quote it")
                data[m.group(1)] = v
        return data


def check_skill(path):
    text = open(path, encoding="utf-8").read()
    fm = parse_frontmatter(path, text)
    folder = os.path.basename(os.path.dirname(path))
    if fm is not None:
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if not name:
            err(path, 1, "frontmatter has no name")
        else:
            if len(name) > 64 or not NAME_OK.match(name):
                err(path, 1, f"name {name!r} must be 1-64 chars of lowercase letters, digits and single hyphens")
            if name != folder:
                err(path, 1, f"name {name!r} does not match the folder name {folder!r}")
        if not desc.strip():
            err(path, 1, "frontmatter has no description")
        elif len(desc) > 1024:
            err(path, 1, f"description is {len(desc)} characters (max 1024)")
        else:
            desc_line = 1
            for i, ln in enumerate(text.split("\n"), 1):
                if ln.startswith("description:"):
                    desc_line = i
                    break
            check_acronyms(
                path,
                desc,
                first_line=desc_line,
                scope="the frontmatter description (agent tools load it on its own)",
            )
    n = text.count("\n") + 1
    if n > 500:
        warn(path, 1, f"{n} lines; the format recommends keeping SKILL.md under 500 lines")
    check_acronyms(path, text)


def term_is_explained(text, term):
    """A term is explained only by a terms/glossary list head, or a spelled-out form."""
    # List item heads: "- TERM:", "- TERM / OTHER:", "- OTHER / TERM:"
    if re.search(
        r"(?m)^[-*] (?:[^:\n]+ / )*" + re.escape(term) + r"(?: / [^:\n]+)?:",
        text,
    ):
        return True
    # TERM (spelled out)
    if re.search(r"\b" + re.escape(term) + r" \([^)]*[A-Za-z][^)]*\)", text):
        return True
    # spelled out (TERM)
    if re.search(r"\(" + re.escape(term) + r"\b", text):
        return True
    return False


def check_acronyms(path, text, first_line=1, scope="this file"):
    undefined = {}
    for i, ln in enumerate(text.split("\n"), first_line):
        for m in ACRONYM.finditer(ln):
            a = m.group(0)
            if a in ACRONYM_OK:
                continue
            undefined.setdefault(a, i)
    for a, i in sorted(undefined.items()):
        if term_is_explained(text, a):
            continue
        warn(path, i, f"all-capital term {a} is not explained in {scope}")


def acronym_markdown_paths():
    """README, CONTRIBUTING, and every .md under agent-skills/ except SKILL.md (those are checked with the skill)."""
    paths = [os.path.join(ROOT, "README.md"), os.path.join(ROOT, "CONTRIBUTING.md")]
    for d, dirs, files in os.walk(SKILLS_DIR):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            if f.endswith(".md") and f != "SKILL.md":
                paths.append(os.path.join(d, f))
    return paths


def scrub_file(path):
    rel = os.path.relpath(path, ROOT)
    if rel == SKIP_LOCAL_REL:
        return
    try:
        text = open(path, encoding="utf-8").read()
    except (UnicodeDecodeError, OSError):
        return
    for i, ln in enumerate(text.split("\n"), 1):
        if rel == "LICENSE" and ALLOWED_LINE.match(ln):
            continue
        # Credit lines for adapted work: only the exact upstream Jane Street
        # copyright line, only in a NOTICE or LICENSE file under agent-skills/.
        # Any change to that line (an added email, path or date) is still checked.
        if (rel.startswith("agent-skills" + os.sep)
                and os.path.basename(rel) in ("NOTICE", "LICENSE")
                and ln in CREDIT_COPYRIGHT_LINES):
            continue
        # Attribution lines for credited third-party work are allowed.
        if all(m in ln for m in _ATTRIBUTION_MARKERS):
            continue
        for m in EMAIL_RE.finditer(ln):
            err(path, i, f"privacy scrub hit: {m.group(0)!r}")
        for m in PATH_RE.finditer(ln):
            err(path, i, f"privacy scrub hit: {m.group(0)!r}")
        for m in MONTH_YEAR_RE.finditer(ln):
            err(path, i, f"privacy scrub hit: {m.group(0)!r}")
        if _local_term_res:
            for rx in _local_term_res:
                m = rx.search(ln)
                if m:
                    err(path, i, f"privacy scrub hit: {m.group(0)!r}")
        if A_YEAR.search(ln):
            err(path, i, 'writes the banned phrase for an annual number; write "per year"')


def main():
    global _local_term_res
    if not os.path.isdir(SKILLS_DIR):
        print(f"cannot run: {SKILLS_DIR} not found")
        return 2
    _local_term_res = load_local_terms()
    skills = []
    for d, dirs, files in os.walk(SKILLS_DIR):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        if "SKILL.md" in files:
            skills.append(os.path.join(d, "SKILL.md"))
    if not skills:
        print("cannot run: no SKILL.md files found under agent-skills/")
        return 2
    for p in sorted(skills):
        check_skill(p)
    for p in sorted(acronym_markdown_paths()):
        if os.path.isfile(p):
            check_acronyms(p, open(p, encoding="utf-8").read())
    if _yaml_missing:
        warnings.insert(
            0,
            "PyYAML is not installed. Frontmatter YAML validation is limited and "
            "some invalid YAML will not be caught. Install it with: pip install pyyaml",
        )
    count = 0
    for d, dirs, files in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            if os.path.splitext(f)[1].lower() in TEXT_EXT:
                count += 1
                scrub_file(os.path.join(d, f))
    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    local_note = (
        "optional local terms loaded"
        if _local_term_res is not None
        else "optional local terms file absent (that check skipped)"
    )
    print(
        f"checked {len(skills)} SKILL.md files and scrubbed {count} text files: "
        f"{len(errors)} error(s), {len(warnings)} warning(s); {local_note}"
    )
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
