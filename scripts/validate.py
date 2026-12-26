#!/usr/bin/env python3
"""Validation utility for the Kilo Multi-Agent System repository.

Performs static validation of agent definitions, skills, rules, configuration,
documentation links, and repository hygiene without requiring paid services or
external APIs. Uses the Python standard library only.

This is a static checker. It does not prove runtime compatibility with Kilo.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

ROOT = Path(__file__).resolve().parent.parent

AGENTS_DIR = ROOT / ".kilo" / "agents"
SKILLS_DIR = ROOT / ".kilo" / "skills"
RULES_DIR = ROOT / ".kilo" / "rules"
CONFIG_FILE = ROOT / "kilo.jsonc"
AGENTS_MD = ROOT / "AGENTS.md"
README_MD = ROOT / "README.md"
LICENSE_FILE = ROOT / "LICENSE"

VALID_MODES = {"primary", "subagent", "all"}

# Required frontmatter keys for agent definitions.
AGENT_REQUIRED_KEYS = {"description", "mode", "permission"}
# Required frontmatter keys for skill SKILL.md files.
SKILL_REQUIRED_KEYS = {"name", "description"}

# Patterns that indicate a likely real secret/credential (heuristic).
SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"[Aa][Pp][Ii][_-]?[Kk]ey\s*[:=]\s*[^\s${]{8,}"),
    re.compile(r"[Pp][Aa][Ss][Ss][Ww][Oo][Rr][Dd]\s*[:=]\s*[^\s${]{8,}"),
    re.compile(r"[Ss][Ee][Cc][Rr][Ee][T]\s*[:=]\s*[^\s${]{8,}"),
    re.compile(r"[Tt][Oo][Kk][Ee][Nn]\s*[:=]\s*[^\s${]{8,}"),
]

# Prohibited company-specific references.
PROHIBITED_TERMS = ["vanrise"]

# Stale placeholder markers.
PLACEHOLDER_MARKERS = ["TODO", "TBD", "FIXME", "XXX", "PLACEHOLDER", "your project"]


class Finding:
    def __init__(self, level: str, code: str, message: str, file: str, line: int = 0):
        self.level = level  # error | warning | info
        self.code = code
        self.message = message
        self.file = file
        self.line = line

    def as_dict(self) -> Dict[str, Any]:
        return {
            "level": self.level,
            "code": self.code,
            "message": self.message,
            "file": str(Path(self.file).relative_to(ROOT)) if self.file else "",
            "line": self.line,
        }


class Validator:
    def __init__(self) -> None:
        self.findings: List[Finding] = []

    def add(self, level: str, code: str, message: str, file: str = "", line: int = 0) -> None:
        self.findings.append(Finding(level, code, message, file, line))

    # ------------------------------------------------------------------ #
    # Helpers
    # ------------------------------------------------------------------ #
    def _read_text(self, path: Path) -> str:
        try:
            return path.read_text(encoding="utf-8")
        except OSError as exc:
            self.add("error", "E001", f"Cannot read {path}: {exc}", str(path))
            return ""

    def _strip_jsonc_comments(self, text: str) -> str:
        """Remove // line comments and /* */ block comments outside JSON strings.

        Tracks string state so that ``//`` inside a URL or string value is not
        treated as a comment starter.
        """
        result: List[str] = []
        i = 0
        n = len(text)
        in_string = False
        escape = False
        while i < n:
            ch = text[i]
            nxt = text[i + 1] if i + 1 < n else ""
            if in_string:
                result.append(ch)
                if escape:
                    escape = False
                elif ch == "\\":
                    escape = True
                elif ch == '"':
                    in_string = False
                i += 1
                continue
            # Outside a string.
            if ch == '"':
                in_string = True
                result.append(ch)
                i += 1
                continue
            if ch == "/" and nxt == "/":
                # Line comment: skip to end of line.
                while i < n and text[i] != "\n":
                    i += 1
                continue
            if ch == "/" and nxt == "*":
                # Block comment: skip to closing */.
                i += 2
                while i + 1 < n and not (text[i] == "*" and text[i + 1] == "/"):
                    i += 1
                i += 2
                continue
            result.append(ch)
            i += 1
        return "".join(result)

    def _parse_frontmatter(self, text: str) -> Tuple[Dict[str, Any], str, int]:
        """Parse YAML-like frontmatter between the first two --- lines.

        Supports a subset: scalar key: value and nested maps via indentation.
        Returns (data_dict, body_text, frontmatter_end_line).
        """
        lines = text.split("\n")
        data: Dict[str, Any] = {}
        if not lines or lines[0].strip() != "---":
            return data, text, 0
        # Find closing ---
        end_idx = None
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                end_idx = i
                break
        if end_idx is None:
            return data, text, 0
        fm_lines = lines[1:end_idx]
        body = "\n".join(lines[end_idx + 1 :])
        data = self._parse_indented_map(fm_lines, 0)
        return data, body, end_idx + 1

    def _parse_indented_map(self, lines: List[str], base_indent: int) -> Dict[str, Any]:
        """Parse a nested map from indented ``key: value`` lines."""
        result: Dict[str, Any] = {}
        i = 0
        n = len(lines)
        while i < n:
            raw = lines[i]
            stripped = raw.strip()
            if not stripped or stripped.startswith("#"):
                i += 1
                continue
            indent = len(raw) - len(raw.lstrip(" "))
            if indent < base_indent:
                break
            if indent > base_indent:
                i += 1
                continue
            if ":" not in stripped:
                i += 1
                continue
            key, _, value = stripped.partition(":")
            key = key.strip()
            value = value.strip()
            # Remove surrounding quotes from value.
            if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
                value = value[1:-1]
            if value == "":
                # Nested block follows at deeper indent.
                nested: Dict[str, Any] = {}
                j = i + 1
                while j < n:
                    nraw = lines[j]
                    nstripped = nraw.strip()
                    if not nstripped or nstripped.startswith("#"):
                        j += 1
                        continue
                    nindent = len(nraw) - len(nraw.lstrip(" "))
                    if nindent <= indent:
                        break
                    # Parse one level deeper.
                    sub = self._parse_indented_map(lines[j:], indent + 1)
                    if sub:
                        # Determine how many lines were consumed by tracking keys.
                        pass
                    break
                # Simpler: collect contiguous deeper-indent lines for this key.
                block: List[str] = []
                j = i + 1
                while j < n:
                    braw = lines[j]
                    bstripped = braw.strip()
                    if not bstripped or bstripped.startswith("#"):
                        j += 1
                        continue
                    bindent = len(braw) - len(braw.lstrip(" "))
                    if bindent <= indent:
                        break
                    block.append(braw[bindent:])
                    j += 1
                result[key] = self._parse_indented_map(block, 0) if block else {}
                i = j
            else:
                # Convert scalar booleans / numbers where obvious.
                if value.lower() == "true":
                    value = True
                elif value.lower() == "false":
                    value = False
                result[key] = value
                i += 1
        return result

    # ------------------------------------------------------------------ #
    # Check groups
    # ------------------------------------------------------------------ #
    def check_required_files(self) -> None:
        required = [
            README_MD, AGENTS_MD, CONFIG_FILE, LICENSE_FILE,
            AGENTS_DIR, SKILLS_DIR, RULES_DIR,
        ]
        for path in required:
            if not path.exists():
                self.add("error", "E101", f"Required path missing: {path}", str(path))

    def check_kilo_jsonc(self) -> None:
        if not CONFIG_FILE.exists():
            return
        text = self._read_text(CONFIG_FILE)
        if not text:
            return
        try:
            cleaned = self._strip_jsonc_comments(text)
            data = json.loads(cleaned)
        except json.JSONDecodeError as exc:
            self.add("error", "E201", f"kilo.jsonc is not valid JSONC: {exc}", str(CONFIG_FILE))
            return
        if "$schema" not in data:
            self.add("warning", "W201", "kilo.jsonc missing $schema field", str(CONFIG_FILE))
        instructions = data.get("instructions")
        if not isinstance(instructions, list) or not instructions:
            self.add("warning", "W202", "kilo.jsonc instructions list missing or empty", str(CONFIG_FILE))

    def check_agents(self) -> None:
        if not AGENTS_DIR.exists():
            return
        agent_files = sorted(AGENTS_DIR.glob("*.md"))
        seen_names: Dict[str, str] = {}
        for path in agent_files:
            text = self._read_text(path)
            if not text:
                continue
            data, _, _ = self._parse_frontmatter(text)
            fname = path.stem
            # Description
            if "description" not in data or not data["description"]:
                self.add("warning", "W301", f"Agent {fname} missing description", str(path))
            # Mode
            mode = data.get("mode")
            if mode not in VALID_MODES:
                self.add("error", "E301", f"Agent {fname} has invalid or missing mode: {mode!r}", str(path))
            # Permission block
            perm = data.get("permission")
            if not isinstance(perm, dict):
                self.add("error", "E302", f"Agent {fname} missing permission block", str(path))
            else:
                self._check_agent_permissions(fname, perm, path)
            # Delegation targets reference existing agents
            task_perm = perm.get("task") if isinstance(perm, dict) else {}
            if isinstance(task_perm, dict):
                for target in task_perm:
                    if target == "*":
                        continue
                    target_file = AGENTS_DIR / f"{target}.md"
                    if not target_file.exists():
                        self.add("error", "E303", f"Agent {fname} delegates to unknown agent '{target}'", str(path), )
            # Name uniqueness (use description as the logical name)
            desc = str(data.get("description", ""))
            if desc in seen_names:
                self.add("error", "E304", f"Duplicate agent description '{desc}' in {fname} and {seen_names[desc]}", str(path))
            else:
                seen_names[desc] = fname
            # Frontmatter presence
            if not text.lstrip().startswith("---"):
                self.add("warning", "W302", f"Agent {fname} missing YAML frontmatter", str(path))

    def _check_agent_permissions(self, fname: str, perm: Dict[str, Any], path: Path) -> None:
        # Least-privilege sanity: flag agents with unrestricted bash or wildcard edit allow.
        bash = perm.get("bash")
        if bash == "allow":
            self.add("warning", "W303", f"Agent {fname} allows unrestricted bash", str(path))
        edit = perm.get("edit")
        if isinstance(edit, dict) and edit.get("*") == "allow":
            self.add("warning", "W304", f"Agent {fname} allows unrestricted edit ('*': allow)", str(path))
        # Code Reviewer must not have edit permission.
        if fname == "code-reviewer" and isinstance(edit, dict) and any(v == "allow" for v in edit.values()):
            self.add("warning", "W305", f"Code Reviewer {fname} has edit allow permissions (should be read-only)", str(path))

    def check_skills(self) -> None:
        if not SKILLS_DIR.exists():
            return
        skill_dirs = sorted([d for d in SKILLS_DIR.iterdir() if d.is_dir()])
        seen_names: Dict[str, str] = {}
        for skill_dir in skill_dirs:
            skill_file = skill_dir / "SKILL.md"
            if not skill_file.exists():
                self.add("error", "E401", f"Skill directory {skill_dir.name} missing SKILL.md", str(skill_dir))
                continue
            text = self._read_text(skill_file)
            if not text:
                continue
            data, _, _ = self._parse_frontmatter(text)
            name = data.get("name")
            desc = data.get("description")
            if not name:
                self.add("error", "E402", f"Skill {skill_dir.name} missing frontmatter 'name'", str(skill_file))
            elif not desc:
                self.add("warning", "W401", f"Skill {name} missing description", str(skill_file))
            if name in seen_names:
                self.add("error", "E403", f"Duplicate skill name '{name}' in {skill_dir.name} and {seen_names[name]}", str(skill_file))
            else:
                seen_names[name] = skill_dir.name
            if skill_dir.name != name:
                self.add("warning", "W402", f"Skill directory {skill_dir.name} != frontmatter name {name}", str(skill_file))

    def check_rules(self) -> None:
        if not RULES_DIR.exists():
            return
        rule_files = sorted(RULES_DIR.glob("*.md"))
        if not rule_files:
            self.add("warning", "W501", "No rule files found in .kilo/rules/", str(RULES_DIR))
        for path in rule_files:
            text = self._read_text(path)
            if not text:
                continue
            if not text.lstrip().startswith("#"):
                self.add("warning", "W502", f"Rule {path.name} missing a title heading", str(path))

    def check_links(self) -> None:
        link_re = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")
        md_files = list(ROOT.rglob("*.md"))
        for path in md_files:
            if ".git" in path.parts:
                continue
            text = self._read_text(path)
            for m in link_re.finditer(text):
                url = m.group(2)
                if url.startswith(("http://", "https://", "mailto:")):
                    continue
                # Strip fragment/anchor.
                target_url = url.split("#", 1)[0]
                if not target_url:
                    continue
                target = (path.parent / target_url)
                if not target.exists():
                    self.add("error", "E601", f"Broken link [{m.group(1)}]({url})", str(path))

    def check_readme_links(self) -> None:
        # Covered by check_links; kept for clarity.
        pass

    def check_secrets(self) -> None:
        for path in ROOT.rglob("*"):
            if ".git" in path.parts:
                continue
            if path.name == "validate.py" and path.parent.name == "scripts":
                continue
            if not path.is_file():
                continue
            if path.name == "LICENSE":
                continue
            # Skip binary-ish / lock files.
            if path.suffix in {".lock", ".png", ".jpg", ".gif", ".ico", ".svg"}:
                continue
            text = self._read_text(path)
            for i, line in enumerate(text.split("\n"), start=1):
                for pat in SECRET_PATTERNS:
                    if pat.search(line):
                        self.add("warning", "W701", f"Possible secret/credential on line {i}", str(path), i)
                        break

    def check_prohibited_terms(self) -> None:
        for path in ROOT.rglob("*"):
            if ".git" in path.parts:
                continue
            if path.name == "validate.py" and path.parent.name == "scripts":
                continue
            if not path.is_file():
                continue
            text = self._read_text(path)
            for i, line in enumerate(text.split("\n"), start=1):
                low = line.lower()
                for term in PROHIBITED_TERMS:
                    if term in low:
                        self.add("error", "E801", f"Prohibited term '{term}' found on line {i}", str(path), i)
                        break

    def check_placeholders(self) -> None:
        marker_res = [re.compile(r"\b" + re.escape(m) + r"\b", re.I) for m in PLACEHOLDER_MARKERS]
        for path in ROOT.rglob("*"):
            if ".git" in path.parts:
                continue
            if path.name == "validate.py" and path.parent.name == "scripts":
                continue
            if not path.is_file():
                continue
            text = self._read_text(path)
            for i, line in enumerate(text.split("\n"), start=1):
                for rx in marker_res:
                    if rx.search(line):
                        self.add("info", "I901", f"Stale placeholder '{rx.pattern}' on line {i}", str(path), i)
                        break

    def check_agent_skill_consistency(self) -> None:
        # Skills referenced in agent permission blocks must exist as skill dirs.
        if not AGENTS_DIR.exists() or not SKILLS_DIR.exists():
            return
        available_skills = {d.name for d in SKILLS_DIR.iterdir() if d.is_dir()}
        for path in sorted(AGENTS_DIR.glob("*.md")):
            text = self._read_text(path)
            if not text:
                continue
            data, _, _ = self._parse_frontmatter(text)
            perm = data.get("permission")
            if not isinstance(perm, dict):
                continue
            skills = perm.get("skill")
            if isinstance(skills, dict):
                for skill_name in skills:
                    if skill_name == "*":
                        continue
                    if skill_name not in available_skills:
                        self.add("error", "E306", f"Agent {path.stem} references unknown skill '{skill_name}'", str(path))

    # ------------------------------------------------------------------ #
    # Reporting
    # ------------------------------------------------------------------ #
    def summary(self) -> Dict[str, Any]:
        counts = {"error": 0, "warning": 0, "info": 0}
        for f in self.findings:
            counts[f.level] = counts.get(f.level, 0) + 1
        return {
            "counts": counts,
            "findings": [f.as_dict() for f in self.findings],
            "has_errors": counts["error"] > 0,
        }

    def print_report(self, json_out: bool = False) -> None:
        summary = self.summary()
        if json_out:
            print(json.dumps(summary, indent=2))
            return
        print("=== Kilo Multi-Agent System Validation Report ===")
        print(f"Errors:   {summary['counts']['error']}")
        print(f"Warnings: {summary['counts']['warning']}")
        print(f"Info:     {summary['counts']['info']}")
        print()
        for f in self.findings:
            marker = {"error": "ERROR", "warning": "WARN", "info": "INFO"}[f.level]
            loc = f"{Path(f.file).relative_to(ROOT)}"
            if f.line:
                loc += f":{f.line}"
            print(f"[{marker}] {f.code}: {f.message}   ({loc})")
        print()
        if summary["has_errors"]:
            print("VALIDATION FAILED: critical errors found.")
        else:
            print("VALIDATION PASSED: no critical errors.")


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(description="Validate the Kilo Multi-Agent System repository.")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON report.")
    args = parser.parse_args()

    v = Validator()
    v.check_required_files()
    v.check_kilo_jsonc()
    v.check_agents()
    v.check_skills()
    v.check_rules()
    v.check_links()
    v.check_secrets()
    v.check_prohibited_terms()
    v.check_placeholders()
    v.check_agent_skill_consistency()

    v.print_report(json_out=args.json)
    return 1 if v.summary()["has_errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
