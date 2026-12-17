"""Checks the plugin's setup questions (userConfig in plugin.json) and its workflow scripts.

Standard library only: no network and no claude CLI. The tests that run a workflow script use Node if
it's installed, with every agent() call answered by a stub, and skip when Node isn't there.
"""
import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "jonahs-stack-expert"
MANIFEST = PLUGIN / ".claude-plugin" / "plugin.json"
WORKFLOWS = PLUGIN / "workflows"
NODE = shutil.which("node")

OPTION_FIELDS = {"type", "title", "description", "required", "default", "options", "multiple",
                 "sensitive", "min", "max"}
OPTION_TYPES = {"string", "number", "boolean", "directory", "file"}
KEY_NAME = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
REFERENCE = re.compile(r"\$\{user_config\.([A-Za-z0-9_]+)\}")
BANNED_IN_WORKFLOWS = {
    "Date.now()": r"\bDate\.now\s*\(",
    "Math.random()": r"\bMath\.random\s*\(",
    "new Date()": r"\bnew\s+Date\s*\(",
    "import()": r"\bimport\s*\(",
    "an import statement": r"^\s*import\s",
    "require()": r"\brequire\s*\(",
}


def user_config():
    return json.loads(MANIFEST.read_text(encoding="utf-8")).get("userConfig") or {}


def plugin_text_files():
    return [p for p in PLUGIN.rglob("*") if p.is_file() and p.suffix in {".md", ".json", ".js"}]


def meta_block(text):
    """The `{...}` after `export const meta =`, found by matching braces outside quoted strings."""
    start = text.index("{", text.index("export const meta ="))
    depth, quote, i = 0, None, start
    while i < len(text):
        c = text[i]
        if quote:
            if c == "\\":
                i += 1
            elif c == quote:
                quote = None
        elif c in "'\"`":
            quote = c
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return text[start:i + 1]
        i += 1
    raise ValueError("meta block never closes")


def without_strings(code):
    return re.sub(r"'(?:\\.|[^'\\])*'|\"(?:\\.|[^\"\\])*\"", "''", code)


class TestUserConfig(unittest.TestCase):
    """The setup questions must load on every install and never block it."""

    def setUp(self):
        self.config = user_config()

    def test_there_are_setup_questions(self):
        self.assertIsInstance(self.config, dict)
        self.assertGreater(len(self.config), 0)

    def test_keys_are_valid_names(self):
        bad = [k for k in self.config if not KEY_NAME.match(k)]
        self.assertEqual(bad, [])

    def test_only_known_fields_and_types(self):
        for key, opt in self.config.items():
            with self.subTest(key=key):
                self.assertIsInstance(opt, dict)
                self.assertEqual(set(opt) - OPTION_FIELDS, set(), "unknown field fails to load")
                self.assertIn(opt.get("type"), OPTION_TYPES)
                for field in ("title", "description"):
                    self.assertIsInstance(opt.get(field), str)
                    self.assertTrue(opt[field].strip(), f"{field} is required by the manifest schema")

    def test_nothing_sensitive(self):
        self.assertEqual([k for k, o in self.config.items() if "sensitive" in o], [])

    def test_install_never_blocks(self):
        blocking = [k for k, o in self.config.items() if o.get("required") and "default" not in o]
        self.assertEqual(blocking, [])

    def test_defaults_match_their_type(self):
        for key, opt in self.config.items():
            if "default" not in opt:
                continue
            value, kind = opt["default"], opt["type"]
            with self.subTest(key=key):
                if kind == "boolean":
                    self.assertIsInstance(value, bool)
                elif kind == "number":
                    self.assertTrue(isinstance(value, (int, float)) and not isinstance(value, bool))
                elif opt.get("multiple"):
                    self.assertTrue(isinstance(value, list) and all(isinstance(v, str) for v in value))
                else:
                    self.assertIsInstance(value, str)

    def test_options_are_plain_labels_with_a_listed_default(self):
        for key, opt in self.config.items():
            if "options" not in opt:
                continue
            with self.subTest(key=key):
                self.assertEqual(opt["type"], "string")
                self.assertFalse(opt.get("multiple") or opt.get("sensitive"))
                labels = opt["options"]
                self.assertTrue(labels and all(isinstance(v, str) and 1 <= len(v) <= 64 for v in labels))
                self.assertEqual(len(labels), len(set(labels)))
                self.assertTrue(opt.get("required") or opt.get("default") in labels)

    def test_every_setting_is_used_somewhere(self):
        used = set()
        for path in plugin_text_files():
            if path != MANIFEST:
                used.update(REFERENCE.findall(path.read_text(encoding="utf-8")))
        self.assertEqual(sorted(set(self.config) - used), [])

    def test_every_reference_points_at_a_real_setting(self):
        unknown = []
        for path in plugin_text_files():
            for key in REFERENCE.findall(path.read_text(encoding="utf-8")):
                if key not in self.config:
                    unknown.append(f"{path.relative_to(ROOT)}: {key}")
        self.assertEqual(unknown, [])


class TestWorkflowFiles(unittest.TestCase):
    """Rules from the workflows docs: meta first as a plain literal, and nothing that breaks resume."""

    def setUp(self):
        self.files = sorted(WORKFLOWS.glob("*.js"))

    def test_the_plugin_ships_a_workflow(self):
        self.assertGreater(len(self.files), 0)

    def test_meta_is_the_first_statement(self):
        for path in self.files:
            with self.subTest(path.name):
                self.assertTrue(path.read_text(encoding="utf-8").startswith("export const meta = {"))

    def test_meta_is_a_plain_literal(self):
        for path in self.files:
            meta = meta_block(path.read_text(encoding="utf-8"))
            with self.subTest(path.name):
                self.assertNotIn("`", meta)
                self.assertNotIn("${", meta)
                bare = without_strings(meta)
                self.assertNotIn("...", bare)
                self.assertNotIn("(", bare)

    def test_meta_has_name_and_description(self):
        for path in self.files:
            meta = meta_block(path.read_text(encoding="utf-8"))
            with self.subTest(path.name):
                name = re.search(r"^\s*name:\s*'([^']+)'", meta, re.M)
                desc = re.search(r"^\s*description:\s*'([^']+)'", meta, re.M)
                self.assertIsNotNone(name)
                self.assertIsNotNone(desc)
                self.assertEqual(name.group(1), path.stem, "the command name should match the file")
                self.assertRegex(name.group(1), r"^[a-z0-9]+(-[a-z0-9]+)*$")

    def test_phase_titles_match_the_phase_calls(self):
        for path in self.files:
            text = path.read_text(encoding="utf-8")
            meta = meta_block(text)
            body = text[text.index(meta) + len(meta):]
            titles = re.findall(r"\btitle:\s*'([^']+)'", meta)
            called = set(re.findall(r"\bphase\(\s*'([^']+)'\s*\)", body))
            tagged = set(re.findall(r"\bphase:\s*'([^']+)'", body))
            with self.subTest(path.name):
                self.assertEqual(len(titles), len(set(titles)), "phase titles repeat")
                self.assertEqual(set(titles), called)
                self.assertEqual(tagged - set(titles), set())

    def test_nothing_that_breaks_resume(self):
        for path in self.files:
            text = path.read_text(encoding="utf-8")
            for label, pattern in BANNED_IN_WORKFLOWS.items():
                with self.subTest(path.name, banned=label):
                    self.assertIsNone(re.search(pattern, text, re.M))


HARNESS = r"""
const fs = require('fs');
const [scriptPath, fixturePath] = process.argv.slice(2);
const fixture = JSON.parse(fs.readFileSync(fixturePath, 'utf8'));
const calls = [], logs = [], phases = [];
globalThis.args = fixture.args === null ? undefined : fixture.args;
globalThis.budget = { total: null, spent: () => 0, remaining: () => Infinity };
globalThis.log = (m) => { logs.push(String(m)); };
globalThis.phase = (t) => { phases.push(t); };
globalThis.agent = async (prompt, opts = {}) => {
  calls.push({ label: opts.label || '', agentType: opts.agentType || null, hasSchema: !!opts.schema, prompt });
  const answer = fixture.answers[opts.label];
  if (answer === undefined || answer === null) return null;
  if (answer.__throwWithAgentType && opts.agentType) throw new Error('unknown agent type');
  if (answer.__throw) throw new Error('agent failed');
  const { __throwWithAgentType, ...rest } = answer;
  return rest;
};
globalThis.parallel = async (thunks) => Promise.all(thunks.map((t) => Promise.resolve().then(t).catch(() => null)));
globalThis.pipeline = async (items, ...stages) => Promise.all(items.map(async (item, i) => {
  let value = item;
  try { for (const s of stages) value = await s(value, item, i); return value; } catch (e) { return null; }
}));
const body = fs.readFileSync(scriptPath, 'utf8').replace('export const meta', 'const meta');
const run = new (Object.getPrototypeOf(async function () {}).constructor)(body);
run().then(
  (result) => { process.stdout.write(JSON.stringify({ result: result === undefined ? null : result, calls, logs, phases })); },
  (err) => { process.stdout.write(JSON.stringify({ error: String(err && err.stack || err), calls, logs, phases })); },
);
"""

READ_OK = {"opened": True, "source": "file", "path": "page.md", "kind": "landing page",
           "audience": "people with a wobbly chair", "goal": "book a repair", "visual": False,
           "makesClaims": True, "problem": ""}


def finding(text, severity="important"):
    return {"checked": True, "couldNotCheck": "",
            "findings": [{"where": "first line", "problem": text, "fix": "say it plainly",
                          "severity": severity, "evidence": "line 1"}]}


MERGED = {"verdict": "fix these first", "summary": "Two fixes before it goes out.",
          "fixes": [{"rank": 1, "severity": "blocker", "where": "price line", "problem": "price has no source",
                     "fix": "check it against the price list", "raisedBy": ["Facts"]}],
          "disagreements": [], "notChecked": []}

CHECKERS = ["Facts", "Plain words", "Will it work", "Fresh eyes"]


@unittest.skipUnless(NODE, "Node isn't installed, so the workflow run tests are skipped")
class TestExpertReviewRuns(unittest.TestCase):
    """Runs workflows/expert-review.js with stubbed agents and checks what it does."""

    SCRIPT = WORKFLOWS / "expert-review.js"

    def run_script(self, args, answers):
        with tempfile.TemporaryDirectory() as tmp:
            harness = Path(tmp) / "harness.js"
            fixture = Path(tmp) / "fixture.json"
            harness.write_text(HARNESS, encoding="utf-8")
            fixture.write_text(json.dumps({"args": args, "answers": answers}), encoding="utf-8")
            done = subprocess.run([NODE, str(harness), str(self.SCRIPT), str(fixture)],
                                  capture_output=True, text=True, encoding="utf-8", timeout=60)
        self.assertEqual(done.returncode, 0, done.stderr)
        out = json.loads(done.stdout)
        self.assertNotIn("error", out, out.get("error"))
        return out

    def full_answers(self, read=READ_OK):
        answers = {"Read the piece": read, "Merge": MERGED}
        for name in CHECKERS + ["Look and layout"]:
            answers[name] = finding(f"{name} problem")
        return answers

    def test_no_args_explains_how_to_run_it_and_starts_nothing(self):
        for empty in (None, "", "   ", {}, []):
            with self.subTest(args=empty):
                out = self.run_script(empty, {})
                self.assertEqual(out["calls"], [])
                self.assertIsInstance(out["result"], str)
                self.assertIn("/jonahs-stack-expert:expert-review", out["result"])

    def test_a_file_it_cannot_open_stops_after_one_helper(self):
        read = dict(READ_OK, opened=False, problem="no file at page.md")
        out = self.run_script("page.md", {"Read the piece": read})
        self.assertEqual(len(out["calls"]), 1)
        self.assertIsInstance(out["result"], str)
        self.assertIn("no file at page.md", out["result"])

    def test_text_piece_runs_four_checkers_then_one_merge(self):
        out = self.run_script("Our chairs are fixed in a day. Book now.", self.full_answers())
        labels = [c["label"] for c in out["calls"]]
        self.assertEqual(labels[0], "Read the piece")
        self.assertEqual(sorted(labels[1:-1]), sorted(CHECKERS))
        self.assertEqual(labels[-1], "Merge")
        self.assertTrue(all(c["hasSchema"] for c in out["calls"]))
        self.assertTrue(any("Look and layout" in line for line in out["logs"]), "a skipped checker is logged")
        self.assertEqual(out["result"]["verdict"], "fix these first")
        self.assertEqual(out["result"]["fixes"][0]["problem"], "price has no source")

    def test_visual_piece_adds_the_design_check_and_stays_under_eight_helpers(self):
        out = self.run_script("page.html", self.full_answers(dict(READ_OK, visual=True)))
        labels = [c["label"] for c in out["calls"]]
        self.assertIn("Look and layout", labels)
        self.assertLessEqual(len(labels), 7)

    def test_the_merge_sees_every_checkers_findings(self):
        out = self.run_script("page.md", self.full_answers())
        merge_prompt = out["calls"][-1]["prompt"]
        for name in CHECKERS:
            self.assertIn(f"{name} problem", merge_prompt)

    def test_missing_kit_helper_falls_back_to_a_plain_one(self):
        answers = self.full_answers()
        answers["Facts"] = dict(finding("Facts problem"), __throwWithAgentType=True)
        out = self.run_script("page.md", answers)
        facts = [c for c in out["calls"] if c["label"] == "Facts"]
        self.assertEqual(len(facts), 2)
        self.assertIsNotNone(facts[0]["agentType"])
        self.assertIsNone(facts[1]["agentType"])
        self.assertIn("Facts problem", out["calls"][-1]["prompt"])

    def test_no_checker_came_back_means_no_merge_and_a_clear_message(self):
        out = self.run_script("page.md", {"Read the piece": READ_OK})
        self.assertNotIn("Merge", [c["label"] for c in out["calls"]])
        self.assertIsInstance(out["result"], str)
        self.assertIn("No checker", out["result"])

    def test_a_clean_piece_skips_the_merge(self):
        answers = self.full_answers()
        for name in CHECKERS:
            answers[name] = {"checked": True, "couldNotCheck": "", "findings": []}
        out = self.run_script("page.md", answers)
        self.assertNotIn("Merge", [c["label"] for c in out["calls"]])
        self.assertEqual(out["result"]["fixes"], [])
        self.assertEqual(out["result"]["verdict"], "ready to ship")


if __name__ == "__main__":
    unittest.main()
