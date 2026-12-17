"""Checks every helper's settings: model, effort and (where set) memory.

Run from the repo top:  python -m unittest tests/test_helpers.py -v
No network, no Claude needed. It reads the helper files and checks the settings Claude Code accepts.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AGENTS = ROOT / "plugins" / "jonahs-stack-expert" / "agents"

MODELS = {"opus", "sonnet", "haiku", "fable", "inherit"}
EFFORTS = {"low", "medium", "high", "xhigh", "max"}
MEMORY = {"user", "project", "local"}
# Plugin helpers ignore these, so setting them would only mislead a reader.
IGNORED_IN_PLUGINS = {"hooks", "mcpServers", "permissionMode", "initialPrompt"}


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        return None, text
    fields = {}
    for line in m.group(1).splitlines():
        kv = re.match(r"^([A-Za-z][A-Za-z0-9_]*):\s*(.*)$", line)
        if kv:
            fields[kv.group(1)] = kv.group(2).strip().strip('"')
    return fields, text[m.end():]


class HelperSettings(unittest.TestCase):
    def setUp(self):
        self.files = sorted(AGENTS.glob("*.md"))

    def test_72_helpers(self):
        self.assertEqual(len(self.files), 72)

    def test_every_helper_has_model_and_effort(self):
        for f in self.files:
            fm, _ = frontmatter(f)
            self.assertIsNotNone(fm, f.name)
            self.assertIn(fm.get("model"), MODELS, f"{f.name}: model")
            self.assertIn(fm.get("effort"), EFFORTS, f"{f.name}: effort")

    def test_name_matches_file(self):
        for f in self.files:
            fm, _ = frontmatter(f)
            self.assertEqual(fm.get("name"), f.stem, f.name)

    def test_no_fields_plugins_ignore(self):
        for f in self.files:
            fm, _ = frontmatter(f)
            self.assertFalse(IGNORED_IN_PLUGINS & set(fm), f"{f.name}: {IGNORED_IN_PLUGINS & set(fm)}")

    def test_memory_helpers_say_what_to_keep_and_never_store(self):
        with_memory = 0
        for f in self.files:
            fm, body = frontmatter(f)
            if "memory" not in fm:
                continue
            with_memory += 1
            self.assertIn(fm["memory"], MEMORY, f"{f.name}: memory scope")
            low = body.lower()
            self.assertIn("what to remember", low, f"{f.name}: no 'What to remember' section")
            self.assertIn("password", low, f"{f.name}: must say it never stores passwords")
            self.assertRegex(low, r"\bkeys?\b|tokens?", f"{f.name}: must say it never stores keys")
        self.assertGreater(with_memory, 0, "no helper has memory")
        self.assertLess(with_memory, len(self.files), "memory should go only to helpers that gain from it")

    def test_effort_rule_is_written_down(self):
        doc = (ROOT / "docs" / "SPENDING-WISELY.md").read_text(encoding="utf-8").lower()
        self.assertIn("effort", doc)
        self.assertIn("memory", doc)


if __name__ == "__main__":
    unittest.main()
