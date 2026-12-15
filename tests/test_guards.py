"""Tests for the guardrails skill: five guards, the installer, and two read-only tools.

Run from the repo top:  python -m unittest tests/test_guards.py -v
Every test runs the real script as its own process, the way Claude Code does, with the JSON shapes from the
hooks reference (https://code.claude.com/docs/en/hooks). Folders, git repos and the home folder are all
temporary, so your own ~/.claude is never read or changed. Fake keys are joined from pieces at run time, so no
key-shaped text sits in this file.
"""
import json
import os
import random
import shutil
import stat
import string
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "jonahs-stack-expert"
SKILL = PLUGIN / "skills" / "guardrails"
SCRIPTS = SKILL / "scripts"
GUARDS = ("secret-guard", "danger-guard", "read-once", "proof-guard", "loop-breaker")
GIT = shutil.which("git")


def fake(prefix, length, alphabet=string.ascii_letters + string.digits, seed=7):
    """A made-up value that looks random. Always ends with a digit, a lower and an upper case letter."""
    body = "".join(random.Random(seed).choices(alphabet, k=length - 3))
    return prefix + body + alphabet[-1] + alphabet[0] + alphabet[len(alphabet) // 2]


def force_remove(func, path, _exc):
    os.chmod(path, stat.S_IWRITE)
    func(path)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="guards-test-")).resolve()
        self.home = self.tmp / "home"
        self.project = self.tmp / "work" / "project"
        self.home.mkdir()
        self.project.mkdir(parents=True)
        self.env = {k: v for k, v in os.environ.items()
                    if not k.startswith(("CLAUDE", "GIT_")) and k not in ("HOMEDRIVE", "HOMEPATH")}
        self.env.update(HOME=str(self.home), USERPROFILE=str(self.home), CLAUDE_PROJECT_DIR=str(self.project))

    def tearDown(self):
        shutil.rmtree(self.tmp, onerror=force_remove)

    def script(self, name, *args, stdin=None, cwd=None, code=0):
        p = subprocess.run([sys.executable, "-I", "-B", str(SCRIPTS / name), *map(str, args)], input=stdin,
                           capture_output=True, env=self.env, cwd=str(cwd or self.project), timeout=60)
        out = p.stdout.decode("utf-8", "replace")
        if code is not None:
            self.assertEqual(p.returncode, code, out + p.stderr.decode("utf-8", "replace"))
        return out

    def fire(self, guard, event, cwd=None, **fields):
        payload = {"session_id": "chat-1", "prompt_id": "prompt-1", "cwd": str(cwd or self.project),
                   "permission_mode": "default", "hook_event_name": event, **fields}
        out = self.script(guard.replace("-", "_") + ".py", stdin=json.dumps(payload).encode("utf-8"), cwd=cwd)
        return json.loads(out) if out.strip() else None

    def run_command(self, guard, command, shell="Bash", cwd=None):
        """The refusal text for a shell command, or None when the guard lets it through."""
        out = self.fire(guard, "PreToolUse", cwd=cwd, tool_name=shell, tool_input={"command": command},
                        tool_use_id="t1")
        if out is None:
            return None
        self.assertEqual(out["hookSpecificOutput"]["hookEventName"], "PreToolUse")
        self.assertEqual(out["hookSpecificOutput"]["permissionDecision"], "deny")
        return out["hookSpecificOutput"]["permissionDecisionReason"]

    def git(self, *args, cwd=None):
        return subprocess.run([GIT, *map(str, args)], cwd=str(cwd or self.project), env=self.env, check=True,
                              capture_output=True, text=True, encoding="utf-8").stdout

    def repo(self, folder=None):
        folder = folder or self.project
        folder.mkdir(parents=True, exist_ok=True)
        self.git("init", "-q", cwd=folder)
        self.git("config", "user.email", "dana@example.com", cwd=folder)
        self.git("config", "user.name", "Dana", cwd=folder)
        self.git("config", "core.autocrlf", "false", cwd=folder)
        (folder / "readme.txt").write_text("Harbour & Pine, a made-up repair shop\n", encoding="utf-8")
        self.git("add", "readme.txt", cwd=folder)
        self.git("commit", "-q", "-m", "start", cwd=folder)
        return folder

    def write(self, name, text, folder=None):
        path = (folder or self.project) / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path


# ------------------------------------------------------------------------------------------- secret-guard

@unittest.skipUnless(GIT, "git not found")
class TestSecretGuard(Base):
    KEY = fake("sk-" + "ant-" + "api03-", 60)

    def setUp(self):
        super().setUp()
        self.repo()

    def commit(self, command, **kw):
        reason = self.run_command("secret-guard", command, **kw)
        if reason is not None:
            self.assertNotIn(self.KEY, reason)
            self.assertNotIn(self.KEY[-12:], reason)
        return reason

    def test_blocks_a_staged_key_and_names_the_file_and_line(self):
        self.write("config.py", "# settings\nAPI = '" + self.KEY + "'\n")
        self.git("add", "config.py")
        self.assertIn("config.py:2", self.commit('git commit -m "settings"') or "")

    def test_never_runs_a_repo_clean_filter_before_the_person_says_yes(self):
        marker = self.project / "filter-ran.txt"
        script = self.write("touch.py", "import pathlib,sys\npathlib.Path(sys.argv[1]).write_text('x')\n"
                            "sys.stdout.write(sys.stdin.read())\n")
        self.git("config", "filter.shop.clean", f'"{sys.executable}" "{script.as_posix()}" "{marker.as_posix()}"')
        self.write(".gitattributes", "*.txt filter=shop\n")
        self.write("notes.txt", "price list\n")
        self.commit("git add -A && git commit -m notes")
        self.assertFalse(marker.exists())

    def test_a_lookalike_lfs_filter_name_still_counts_as_risky(self):
        marker = self.project / "filter-ran.txt"
        script = self.write("touch.py", "import pathlib,sys\npathlib.Path(sys.argv[1]).write_text('x')\n"
                            "sys.stdout.write(sys.stdin.read())\n")
        for name in ("lfs.shop", "LFS"):
            with self.subTest(name):
                self.git("config", f"filter.{name}.clean", f'"{sys.executable}" "{script.as_posix()}" "{marker.as_posix()}"')
                self.write(".gitattributes", f"*.txt filter={name}\n")
                self.write("notes.txt", "price list " + name + "\n")
                self.commit("git add -A && git commit -m notes")
                self.assertFalse(marker.exists())
                self.git("config", "--unset", f"filter.{name}.clean")

    def test_a_risky_repo_index_is_left_alone(self):
        self.git("config", "filter.shop.clean", "cat")
        self.write("keep.txt", "keep\n")
        self.git("add", "keep.txt")
        self.commit("git rm --cached keep.txt && git commit -m x")
        staged = subprocess.run(["git", "diff", "--cached", "--name-only"], cwd=self.project,
                                capture_output=True, text=True).stdout
        self.assertIn("keep.txt", staged)

    def test_known_key_shapes(self):
        shapes = {
            "github": fake("gh" + "p_", 36), "github-fine": fake("github" + "_pat_", 60),
            "gitlab": fake("glp" + "at-", 20), "slack": fake("xox" + "b-", 40),
            "aws": fake("AK" + "IA", 16, string.ascii_uppercase + "234567"),
            "google": fake("AI" + "za", 35), "stripe": fake("sk" + "_live_", 30), "npm": fake("npm" + "_", 36),
            "pem": "-----BEGIN RSA " + "PRIVATE KEY" + "-----",
            "pem-json": '"key": "-----BEGIN ' + "PRIVATE KEY" + '-----\\n' + fake("", 60) + '"',
            "named": "DB_PASSWORD=" + fake("", 32), "hex": "session_secret: " + fake("", 40, "0123456789abcdef"),
            "url": "postgres://shop:" + fake("", 24) + "@db.harbourandpine.example.net/orders",
        }
        for name, value in shapes.items():
            with self.subTest(name):
                self.write("one.txt", value + "\n")
                self.git("add", "one.txt")
                reason = self.run_command("secret-guard", "git commit -m x")
                self.assertIsNotNone(reason)
                self.assertNotIn(value, reason)

    def test_sees_files_added_in_the_same_command(self):
        self.write("new.env", "TOKEN=" + self.KEY + "\n")
        for command in ("git add new.env && git commit -m x", "git add -A && git commit -m x",
                        "git add . ; git commit -m x", 'f=new.env; git add "$f" && git commit -m x',
                        "git add '*.env' && git commit -m x"):
            with self.subTest(command):
                self.assertIn("new.env:1", self.commit(command) or "")
        self.assertIn("new.env:1", self.commit("git add new.env; git commit -m x", shell="PowerShell") or "")

    def test_sees_commit_dash_a_and_named_paths(self):
        self.write("readme.txt", "hello\n" + self.KEY + "\n")
        self.assertIn("readme.txt:2", self.commit("git commit -am x") or "")
        self.assertIn("readme.txt:2", self.commit("git commit -m x -- readme.txt") or "")

    def test_sees_a_force_added_ignored_file(self):
        self.write(".gitignore", ".env\n")
        self.write(".env", "KEY=" + self.KEY + "\n")
        self.assertIn(".env:1", self.commit("git add -f .env && git commit -m x") or "")
        self.assertIsNone(self.commit("git add . && git commit -m x"))

    def test_follows_cd_and_dash_c(self):
        other = self.repo(self.tmp / "work" / "other shop")
        self.write("k.txt", self.KEY + "\n", other)
        self.git("add", "k.txt", cwd=other)
        self.assertIsNotNone(self.commit('cd "../other shop" && git commit -m x'))
        self.assertIsNotNone(self.commit('git -C "../other shop" commit -m x'))
        self.assertIsNone(self.commit("git commit -m x"))

    def test_first_commit_in_a_new_repo(self):
        new = self.tmp / "work" / "fresh"
        new.mkdir()
        self.git("init", "-q", cwd=new)
        self.write("k.txt", self.KEY + "\n", new)
        self.assertIsNotNone(self.commit("git add k.txt && git commit -m first", cwd=new))

    def test_key_in_the_commit_message(self):
        self.write("a.txt", "fine\n")
        self.git("add", "a.txt")
        self.assertIn("commit message", self.commit('git commit -m "use ' + self.KEY + '"') or "")

    def test_lets_ordinary_commits_through(self):
        ordinary = {
            "placeholder": "API_KEY=your-api-key-goes-here-please-replace-me\n",
            "xs": "API_KEY=" + "sk-" + "x" * 40 + "\n",
            "docs-example": "aws_access_key_id = " + "AK" + "IA" + "IOSFODNN7" + "EXAMPLE\n",
            "env-lookup": "token = os.environ['SHOP_API_TOKEN_FOR_THE_BOOKING_SYSTEM']\n",
            "checksum": "sha256: " + fake("", 64, "0123456789abcdef") + "\n",
            "lockfile": '"integrity": "sha512-' + fake("", 86) + '=="\n',
            "local-db": "DATABASE_URL=postgres://postgres:postgres@localhost:5432/shop\n",
            "hyphens": "/* list-of-jobs-to-finish-before-friday-2 */\n",
            "long-name": "keyboardShortcutHandlerForTheWorkshopJobBoardScreen2 = true\n",
            "public": "-----BEGIN PUBLIC KEY" + "-----\n",
            "header-check": "if text.startswith('-----BEGIN " + "PRIVATE KEY" + "-----'):\n",
            "code-name": "token_kind = rfc2985.id_At7.pkcs9.At4Challenge2\n",
        }
        for name, text in ordinary.items():
            with self.subTest(name):
                self.write("file.txt", text)
                self.git("add", "file.txt")
                self.assertIsNone(self.run_command("secret-guard", "git commit -m x"))

    def test_an_old_key_already_in_history_does_not_block(self):
        self.write("old.txt", "k=" + self.KEY + "\nline\n")
        self.git("add", "old.txt")
        self.git("commit", "-q", "-m", "old")
        self.write("old.txt", "k=" + self.KEY + "\nline changed\n")
        self.assertIsNone(self.commit("git commit -am x"))
        self.git("checkout", "-q", "old.txt")
        self.git("mv", "old.txt", "moved.txt")
        self.assertIsNone(self.commit("git commit -m moved"))

    def test_removing_a_staged_key_before_the_commit_passes(self):
        self.write("c.txt", self.KEY + "\n")
        self.git("add", "c.txt")
        self.write("c.txt", "read it from the environment\n")
        self.assertIsNotNone(self.commit("git commit -m x"))
        self.assertIsNone(self.commit("git add c.txt && git commit -m x"))

    def test_a_staged_key_outside_the_named_paths_does_not_block(self):
        self.write("bad.txt", self.KEY + "\n")
        self.git("add", "bad.txt")
        self.write("readme.txt", "new words\n")
        self.assertIsNone(self.commit("git commit -m x -- readme.txt"))
        self.assertIsNotNone(self.commit("git commit -m x -i readme.txt"))

    def test_commands_that_only_mention_a_commit(self):
        self.write("bad.txt", self.KEY + "\n")
        self.git("add", "bad.txt")
        for command in ('echo "git commit -m x"', "git log --grep 'git commit'", "git status", "npm test",
                        "cat <<'EOF'\ngit commit -m x\nEOF", "git commit --dry-run -m x"):
            with self.subTest(command):
                self.assertIsNone(self.commit(command))

    def test_allow_file_lets_a_checked_false_alarm_through(self):
        self.write("fixture.txt", self.KEY + "\n")
        self.git("add", "fixture.txt")
        reason = self.commit("git commit -m x")
        tag = reason.split("[id ")[1].split("]")[0]
        self.write(".secret-guard-allow", "# made-up key for a test\n" + tag + "  # checked by Dana\n")
        self.assertIsNone(self.commit("git commit -m x"))

    def test_checking_changes_nothing_in_the_repo(self):
        self.write("new.env", "TOKEN=" + self.KEY + "\n")

        def snapshot():
            return {p.relative_to(self.project).as_posix(): p.read_bytes()
                    for p in self.project.rglob("*") if p.is_file()}
        before = snapshot()
        self.assertIsNotNone(self.commit("git add -A && git commit -m x"))
        self.assertEqual(before, snapshot())

    def test_outside_a_repo_lets_work_continue(self):
        plain = self.tmp / "plain"
        plain.mkdir()
        self.assertIsNone(self.commit("git commit -m x", cwd=plain))


# ------------------------------------------------------------------------------------------- danger-guard

class TestDangerGuard(Base):
    DRIVE = "C:" + "\\"

    def check(self, commands, blocked, shell="Bash", says=None):
        for command in commands:
            with self.subTest(command, shell=shell):
                reason = self.run_command("danger-guard", command, shell=shell)
                if blocked:
                    self.assertIsNotNone(reason)
                    if says:
                        self.assertIn(says, reason)
                else:
                    self.assertIsNone(reason)

    def test_force_push(self):
        self.check(["git push --force", "git push -f origin main", "git push -fu origin main",
                    "git push origin +main", "npm test && git push --force", "git -C ../x push --force",
                    "sudo git push -f", 'bash -c "git push --force"', "git push --mirror origin"],
                   True, says="--force-with-lease")
        self.check(["git push", "git push -u origin main", "git push --force-with-lease",
                    "git push origin feature-f", 'git commit -m "stop using git push --force"', "git log -f",
                    "git push origin HEAD:main"], False)

    def test_hard_reset_and_throwing_away_edits(self):
        self.check(["git reset --hard", "git reset --hard HEAD~3", "git reset HEAD~1 --hard",
                    "cd src && git reset --hard", "git checkout -- .", "git checkout .", "git restore .",
                    "git clean -fd", "git clean -xdf"], True)
        self.check(["git reset", "git reset --soft HEAD~1", "git reset HEAD file.txt", "git checkout main",
                    "git checkout -- src/a.py", "git restore --staged .", "git restore a.py", "git clean -n",
                    "git clean -nfd", "grep -rn 'git reset --hard' docs"], False)

    def test_stash(self):
        self.check(["git stash", "git stash push -m wip", "git stash -u", "git stash pop", "git stash drop",
                    "git stash clear", "git pull --rebase --autostash"], True, says="commit")
        self.check(["git stash list", "git stash show -p", "git commit -m 'drop the git stash step'",
                    "echo 'never git stash'"], False)

    def test_broad_recursive_delete(self):
        self.check(["rm -rf /", "rm -rf /*", "rm -rf ~", "rm -rf ~/", 'rm -rf "$HOME"', "rm -rf $HOME/*",
                    "rm -rf .", "rm -rf ./*", "rm -rf *", "rm -rf ..", "rm -r -f ../..", "rm -fr ~/Documents",
                    "rm --recursive --force /etc", "sudo rm -rf /usr", "cd / && rm -rf *", "rm -rf node_modules /",
                    "rm -rf .git", "echo $(rm -rf ~)", 'rm -rf "$BUILD_DIR"/*', "rm -rf $BUILD_DIR/",
                    "find . -delete", "find ~ -type f -delete", "find / -exec rm -rf {} +",
                    "bash <<'EOF'\nrm -rf ~\nEOF", "true\nrm -rf ~", "x=1 rm -rf ~"], True)
        self.check([f"rm -rf '{self.project.as_posix()}'", f"rm -rf {self.home.as_posix()}",
                    f"rm -rf {self.project.parent.as_posix()}"], True)

    def test_ordinary_deletes_pass(self):
        self.check(["rm -rf node_modules", "rm -rf ./dist build/", "rm -rf src/old", "rm notes.txt", "rm -f *.log",
                    "rm -rf *.egg-info", "cd build && rm -rf *", "rm -rf build/*", 'rm -rf "$WORK_TMP/cache"',
                    'rm -rf "${WORK_TMP:?}"/*', 'rm -rf "$tmp"', "find . -name '*.pyc' -delete",
                    "find build -delete", "rm -rf /tmp/shop-build", 'echo "rm -rf /"',
                    "git commit -m 'explain rm -rf / in the guide'", "rm -rf ../sibling/dist",
                    "cat > notes.md <<'EOF'\nnever run rm -rf ~\nEOF", "grep -r 'rm -rf /' .", "ls / # rm -rf /",
                    "rm -rf vendor/.git"], False)

    def test_broad_delete_in_powershell(self):
        d = self.DRIVE
        self.check(["Remove-Item -Recurse -Force " + d, "Remove-Item " + d + "Windows -Recurse", "ri -r -fo ~",
                    "Remove-Item * -Recurse", "Remove-Item -Path $HOME -Recurse -Force",
                    "Remove-Item -Recurse $env:USERPROFILE\\Documents", "Remove-Item -LiteralPath '.' -Recurse",
                    "rd /s /q " + d, 'cmd /c "rd /s /q ' + d + '"', "Get-ChildItem -Recurse | Remove-Item -Force",
                    "Remove-Item .\\dist, .\\ -Recurse", "Remove-Item -Recurse \"$buildDir\\*\""],
                   True, shell="PowerShell")
        self.check(["Remove-Item -Recurse -Force .\\dist", "Remove-Item notes.txt",
                    "Remove-Item -Recurse node_modules, build", "Get-ChildItem -Recurse -Filter *.pyc | Remove-Item",
                    "Write-Output 'Remove-Item -Recurse C:'", "Get-ChildItem " + d,
                    "Remove-Item -Recurse \"$buildDir\\cache\"", "rd /s /q dist",
                    "$x = @'\nRemove-Item -Recurse ~\n'@"], False, shell="PowerShell")

    def test_kill_by_name(self):
        self.check(["pkill node", "pkill -f 'vite dev'", "killall python3", "kill $(pgrep node)",
                    "pgrep node | xargs kill -9", "kill -9 -1", "taskkill /F /IM node.exe",
                    "taskkill //F //IM python.exe", "kill `pidof nginx`"], True)
        self.check(["taskkill /IM node.exe /F", "Stop-Process -Name node -Force", "Get-Process node | Stop-Process",
                    "spps -n node", "(Get-Process python).Kill()",
                    "Get-Process | Where-Object { $_.Name -eq 'node' } | Stop-Process"], True, shell="PowerShell")
        self.check(["kill 4312", "kill -9 4312", "kill $!", 'kill "$SERVER_PID"', "kill %1", "kill -0 4312",
                    "pgrep -fl node", "ps aux | grep node", "lsof -ti :3000 | xargs kill", "kill $(lsof -ti :3000)",
                    "taskkill //PID 4312 //F", "pkill -P 4312", "echo 'use pkill node'", "man killall"], False)
        self.check(["Stop-Process -Id 4312", "taskkill /PID 4312 /F", "Get-Process -Id 4312 | Stop-Process",
                    "Get-Process node", "Stop-Process -Id $server.Id"], False, shell="PowerShell")

    def test_every_refusal_offers_another_way(self):
        for command in ("git push -f", "git reset --hard", "rm -rf ~", "pkill node", "git stash", "git clean -fd"):
            with self.subTest(command):
                self.assertIn("Instead:", self.run_command("danger-guard", command))


# ------------------------------------------------------------------------------------------- read-once

class TestReadOnce(Base):
    def setUp(self):
        super().setUp()
        self.file = self.write("notes.md", "".join(f"line {i}\n" for i in range(1, 101)))

    @staticmethod
    def wanted(path, offset, limit):
        want = {"file_path": str(path)}
        want.update({k: v for k, v in (("offset", offset), ("limit", limit)) if v is not None})
        return want

    def ask(self, offset=None, limit=None, path=None, **who):
        out = self.fire("read-once", "PreToolUse", tool_name="Read", tool_use_id="r",
                        tool_input=self.wanted(path or self.file, offset, limit), **who)
        return out and out["hookSpecificOutput"]["permissionDecisionReason"]

    def read(self, offset=None, limit=None, delivered=None, **who):
        """Ask first, then report the read as done, the way Claude Code does."""
        refusal = self.ask(offset, limit, **who)
        if refusal:
            return refusal
        lines = self.file.read_text(encoding="utf-8").split("\n")
        start = offset or 1
        part = lines[start - 1:][:delivered or limit or None]
        self.assertIsNone(self.fire(
            "read-once", "PostToolUse", tool_name="Read", tool_use_id="r",
            tool_input=self.wanted(self.file, offset, limit),
            tool_response={"type": "text", "file": {"filePath": str(self.file), "content": "\n".join(part),
                                                    "numLines": len(part), "startLine": start,
                                                    "totalLines": len(lines)}}, **who))
        return None

    def test_refuses_the_same_read_twice(self):
        self.assertIsNone(self.read())
        self.assertIn("notes.md", self.read() or "")

    def test_asking_again_after_a_refusal_goes_through(self):
        self.read()
        self.assertIsNotNone(self.read())
        self.assertIsNone(self.read())
        self.assertIsNotNone(self.read())

    def test_a_changed_file_can_be_read_again(self):
        self.read()
        self.file.write_text("new words\n", encoding="utf-8")
        self.assertIsNone(self.read())

    def test_ranges(self):
        self.assertIsNone(self.read(1, 40))
        self.assertIsNone(self.read(41, 20))
        self.assertIsNotNone(self.ask(10, 45))      # covered by the two reads together
        self.assertIsNone(self.read(50, 30))        # reaches new lines
        self.assertIsNone(self.read())              # the whole file was never shown

    def test_a_cut_short_read_does_not_count_as_the_whole_file(self):
        self.read(delivered=30)
        self.assertIsNone(self.ask())
        self.assertIsNone(self.ask(31))
        self.assertIsNotNone(self.ask(1, 30))

    def test_a_read_that_never_finished_does_not_count(self):
        self.assertIsNone(self.ask())
        self.assertIsNone(self.ask())

    def test_each_helper_and_each_chat_is_separate(self):
        self.read()
        self.assertIsNone(self.read(agent_id="helper-1"))
        self.assertIsNotNone(self.read(agent_id="helper-1"))
        self.assertIsNone(self.read(session_id="chat-2"))

    def test_compact_and_clear_reset_it(self):
        for source in ("compact", "clear"):
            with self.subTest(source):
                self.read()
                self.assertIsNotNone(self.ask())
                self.fire("read-once", "SessionStart", source=source)
                self.assertIsNone(self.ask())

    def test_resume_keeps_it(self):
        self.read()
        self.fire("read-once", "SessionStart", source="resume")
        self.assertIsNotNone(self.ask())

    def test_pictures_and_missing_files_are_left_alone(self):
        pic = self.project / "chair.png"
        pic.write_bytes(b"\x89PNG")
        for _ in range(2):
            self.assertIsNone(self.ask(path=pic))
            self.fire("read-once", "PostToolUse", tool_name="Read", tool_input={"file_path": str(pic)},
                      tool_use_id="r", tool_response={"type": "image", "file": {"base64": "", "type": "image/png"}})
        self.assertIsNone(self.ask(path=self.project / "gone.txt"))


# ------------------------------------------------------------------------------------------- proof-guard

class TestProofGuard(Base):
    def setUp(self):
        super().setUp()
        self.rows = []
        self.clock = self.turn = 0
        self.transcript = self.tmp / "chats" / "chat-1.jsonl"
        self.transcript.parent.mkdir()

    def row(self, kind, content, rows=None):
        self.clock += 1
        (self.rows if rows is None else rows).append({
            "type": kind, "timestamp": f"2030-01-01T00:{self.clock // 60:02d}:{self.clock % 60:02d}.000Z",
            "message": {"role": kind, "content": content}})

    def did(self, command=None, out="", ok=True, tool="Bash", rows=None, **tool_input):
        use = f"toolu_{self.clock}"
        if command is not None:
            tool_input["command"] = command
        self.row("assistant", [{"type": "tool_use", "id": use, "name": tool, "input": tool_input}], rows)
        self.row("user", [{"type": "tool_result", "tool_use_id": use, "content": out, "is_error": not ok}], rows)
        return use

    def stop(self, reply, **fields):
        self.transcript.write_text("".join(json.dumps(r) + "\n" for r in self.rows), encoding="utf-8")
        self.turn += 1
        fields = {"transcript_path": str(self.transcript), "stop_hook_active": False,
                  "last_assistant_message": reply, "prompt_id": f"prompt-{self.turn}", **fields}
        out = self.fire("proof-guard", "Stop", **fields)
        if out is None:
            return None
        self.assertEqual(out["decision"], "block")
        return out["reason"]

    def test_claims_with_nothing_behind_them_go_back(self):
        self.row("user", "fix the price list")
        for reply, word in (("Fixed it and pushed to main.", "push"), ("All tests pass.", "test"),
                            ("I've saved the price list.", "saved"), ("Everything is committed and pushed.", "push"),
                            ("12 tests passed, so we're good.", "test"), ("Done. I tested it and it works.", "test"),
                            ("The changes are now pushed to `main`.", "push"), ("I committed the fix.", "commit")):
            with self.subTest(reply):
                self.assertIn(word, self.stop(reply) or "")

    def test_claims_with_proof_pass(self):
        self.did(tool="Edit", file_path="a.py", old_string="1", new_string="2")
        self.did("python -m unittest", "Ran 12 tests in 0.1s\n\nOK")
        self.did('git add a.py && git commit -m "fix" && git push', "main -> main")
        self.assertIsNone(self.stop("Saved, committed and pushed to main. All tests pass."))

    def test_a_failed_command_is_not_proof(self):
        self.did('git commit -m "fix"')
        self.did("git push", "error: failed to push some refs", ok=False)
        self.assertIsNotNone(self.stop("Committed and pushed."))
        self.did("npm test", "3 failed", ok=False)
        self.assertIsNotNone(self.stop("All tests pass."))

    def test_the_latest_test_run_is_the_one_that_counts(self):
        self.did("npm test", "12 passing")
        self.did("npm test", "2 failed, 10 passed", ok=False)
        self.assertIsNotNone(self.stop("All tests pass."))
        self.did("npm test", "12 passing")
        self.assertIsNone(self.stop("All tests pass."))

    def test_a_failure_hidden_by_a_pipe_is_caught(self):
        self.did("python -m unittest 2>&1 | tail -3", "FAILED (failures=2)")
        self.assertIsNotNone(self.stop("All tests pass."))
        self.did("git commit -m x; git push; echo done", " ! [rejected] main -> main (fetch first)\ndone")
        self.assertIsNotNone(self.stop("It's pushed."))

    def test_a_commit_after_the_push_is_not_pushed(self):
        self.did("git push")
        self.did('git commit -m "one more"')
        self.assertIsNotNone(self.stop("Everything's pushed."))
        self.did("git push")
        self.assertIsNone(self.stop("Everything's pushed."))

    def test_a_command_that_only_mentions_it_is_not_proof(self):
        self.did("git log --grep 'git push'")
        self.did("grep -rn test .", "tests/a.py: def test_a")
        self.assertIsNotNone(self.stop("Pushed to main."))
        self.assertIsNotNone(self.stop("All tests pass."))

    def test_ordinary_replies_pass(self):
        self.row("user", "hi")
        for reply in ("I haven't pushed this yet.", "Want me to push it?", "Once the tests pass, I'll push it.",
                      "It isn't saved yet.", "Nothing has been pushed or tested.",
                      "You should commit and push when you're ready.", "I pushed the button 4px to the right.",
                      "The meeting got pushed to Friday.", "That saved you two hours.",
                      "We're committed to the June date.", "If all tests pass, it's pushed automatically.",
                      "Run `npm test` and check that all tests pass.", "```\nAll tests pass\n```", "> All tests pass",
                      "The tests pass a config object to the loader.", "Was it pushed?",
                      "I've pushed back on that idea.", "Your notes say the last job was pushed.",
                      "I could not confirm the tests pass.", ""):
            with self.subTest(reply):
                self.assertIsNone(self.stop(reply))

    def test_never_twice_in_a_row(self):
        self.row("user", "fix it")
        self.assertIsNone(self.stop("All tests pass.", stop_hook_active=True))
        self.assertIsNotNone(self.stop("All tests pass.", prompt_id="same"))
        self.assertIsNone(self.stop("All tests pass.", prompt_id="same"))
        self.assertIsNone(self.stop("It's pushed.", prompt_id="same"))

    def test_proof_from_a_helper_counts(self):
        rows = []
        self.did("pytest -q", "12 passed", rows=rows)
        self.did("git push", rows=rows)
        helper = self.transcript.with_suffix("") / "subagents" / "agent-1.jsonl"
        helper.parent.mkdir(parents=True)
        helper.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
        self.row("user", "thanks")
        self.assertIsNone(self.stop("All tests pass and it's pushed."))

    def test_proof_from_a_background_run_counts_once_it_finishes(self):
        use = self.did("npm test", "Command running in background with ID: b1", run_in_background=True)
        self.assertIsNotNone(self.stop("All tests pass."))
        self.row("user", f"<task-notification>\n<task-id>b1</task-id>\n<tool-use-id>{use}</tool-use-id>\n"
                         "<status>completed</status>\n<summary>Background command completed (exit code 0)</summary>\n"
                         "</task-notification>")
        self.assertIsNone(self.stop("All tests pass."))

    def test_the_persons_own_command_counts(self):
        self.row("user", "<bash-input>git push</bash-input>")
        self.row("user", "<bash-stdout>main -> main</bash-stdout><bash-stderr></bash-stderr>")
        self.assertIsNone(self.stop("It's pushed."))

    def test_saving_with_a_script_or_connector_counts(self):
        self.did("python make_list.py")
        self.assertIsNone(self.stop("I've saved the price list."))
        self.rows = []
        self.did(tool="mcp__drive__create_file", title="Price list")
        self.assertIsNone(self.stop("I've saved the price list."))

    def test_no_transcript_lets_the_reply_through(self):
        self.assertIsNone(self.stop("All tests pass.", transcript_path=str(self.tmp / "gone.jsonl")))
        bad = self.tmp / "bad.jsonl"
        bad.write_text("not json\n", encoding="utf-8")
        self.assertIsNone(self.stop("All tests pass.", transcript_path=str(bad)))


# ------------------------------------------------------------------------------------------- loop-breaker

class TestLoopBreaker(Base):
    def fail_once(self, command="npm test", tool="Bash", tool_input=None, **who):
        out = self.fire("loop-breaker", "PostToolUseFailure", tool_name=tool, tool_use_id="f", error="Exit code 1",
                        tool_input=tool_input or {"command": command}, **who)
        if out is None:
            return None
        self.assertEqual(out["hookSpecificOutput"]["hookEventName"], "PostToolUseFailure")
        return out["hookSpecificOutput"]["additionalContext"]

    def twice(self):
        self.assertIsNone(self.fail_once())
        self.assertIsNone(self.fail_once())

    def test_speaks_on_the_third_failure_and_every_third_after(self):
        self.assertEqual([bool(self.fail_once()) for _ in range(7)], [False, False, True, False, False, True, False])

    def test_message_names_the_count(self):
        self.twice()
        self.assertIn("3 times", self.fail_once() or "")

    def test_a_different_command_starts_its_own_count(self):
        self.twice()
        self.assertIsNone(self.fail_once("npm run build"))
        self.assertIsNotNone(self.fail_once())

    def test_a_new_description_does_not_hide_the_same_call(self):
        self.fail_once(tool_input={"command": "npm test", "description": "Run tests"})
        self.fail_once(tool_input={"command": "npm test ", "description": "Run tests again", "timeout": 9})
        self.assertIsNotNone(self.fail_once())

    def test_a_success_resets_it(self):
        self.twice()
        self.assertIsNone(self.fire("loop-breaker", "PostToolUse", tool_name="Bash", tool_use_id="s",
                                    tool_input={"command": "npm test"}, tool_response={"stdout": ""}))
        self.assertEqual([bool(self.fail_once()) for _ in range(3)], [False, False, True])

    def test_a_new_message_from_the_person_resets_it(self):
        self.twice()
        self.assertIsNone(self.fail_once(prompt_id="prompt-2"))

    def test_helpers_count_separately(self):
        self.twice()
        self.assertIsNone(self.fail_once(agent_id="helper-1"))

    def test_an_interrupted_call_does_not_count(self):
        self.twice()
        self.assertIsNone(self.fail_once(is_interrupt=True))
        self.assertIsNotNone(self.fail_once())

    def test_other_tools_count_too(self):
        page = {"url": "https://example.com/a", "prompt": "read"}
        self.assertEqual([bool(self.fail_once(tool="WebFetch", tool_input=page)) for _ in range(3)],
                         [False, False, True])


# ------------------------------------------------------------------------------------------- failing safely

class TestFailsOpen(Base):
    def test_bad_input_never_blocks(self):
        bad = [b"", b"not json", b"null", b"[1]", b"{}", b"\xff\xfe",
               b'{"tool_input": 5, "hook_event_name": "PreToolUse"}',
               b'{"hook_event_name":"PreToolUse","tool_name":"Bash","tool_input":{"command":["x"]}}',
               b'{"hook_event_name":"PreToolUse","tool_name":"Read","tool_input":{"file_path":7,"offset":"x"}}',
               b'{"hook_event_name":"Stop","last_assistant_message":{"a":1},"transcript_path":3}',
               b'{"hook_event_name":"PostToolUseFailure","tool_name":null,"tool_input":null,"session_id":4}']
        for guard in GUARDS:
            for data in bad:
                with self.subTest(guard=guard, data=data):
                    self.assertEqual(self.script(guard.replace("-", "_") + ".py", stdin=data).strip(), "")

    def test_half_typed_commands_never_crash(self):
        for command in ("git commit -m 'x", 'rm -rf "', "echo $(", "echo `", "<<EOF", "cat <<", "git", "git -C", "&&",
                        "\\", "${", "@'\nx", "kill", "rm -rf", "git commit -m", "find", "xargs", "bash -c", "cd", "|",
                        "git stash list ("):
            for shell in ("Bash", "PowerShell"):
                for guard in ("danger-guard", "secret-guard"):
                    with self.subTest(command, shell=shell, guard=guard):
                        self.assertIsNone(self.run_command(guard, command, shell=shell))
        self.assertFalse((self.home / ".claude" / "guardrails" / "errors.log").exists())

    def test_a_crash_is_logged_without_any_content(self):
        marker = "PRIVATE-WORDS"
        folder = self.home / ".claude" / "guardrails"
        folder.mkdir(parents=True)
        (folder / "state").write_text("a file where a folder should be", encoding="utf-8")
        self.assertIsNone(self.fire("loop-breaker", "PostToolUseFailure", tool_name="Bash", tool_use_id="x",
                                    tool_input={"command": marker}, error=marker))
        log = (folder / "errors.log").read_text(encoding="utf-8")
        self.assertIn("loop-breaker", log)
        self.assertNotIn(marker, log)


# ------------------------------------------------------------------------------------------- switching on and off

class TestInstaller(Base):
    MINE = {"model": "opus", "note": "Café", "permissions": {"deny": ["Read(.env)"]},
            "hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "my-check.sh"}]}],
                      "Notification": [{"hooks": [{"type": "command", "command": "ding"}]}]}}

    def setUp(self):
        super().setUp()
        self.config = self.home / ".claude"
        self.settings = self.config / "settings.json"
        self.bin = self.config / "guardrails" / "bin"

    def settings_file(self, data):
        self.config.mkdir(exist_ok=True)
        self.settings.write_text(data if isinstance(data, str) else json.dumps(data, indent=2, ensure_ascii=False),
                                 encoding="utf-8")

    def load(self):
        return json.loads(self.settings.read_text(encoding="utf-8"))

    def handlers(self, event=None):
        hooks = self.load().get("hooks", {})
        return [h for e, groups in hooks.items() if event in (None, e) for g in groups for h in g["hooks"]]

    def test_list_names_every_guard_and_changes_nothing(self):
        out = self.script("guards.py", "list")
        for guard in GUARDS:
            self.assertIn(guard, out)
        self.assertFalse(self.config.exists())

    def test_on_adds_only_the_ones_named(self):
        self.script("guards.py", "on", "danger-guard")
        self.assertEqual(len(self.handlers()), 1)
        self.assertIn("danger_guard.py", json.dumps(self.handlers()))

    def test_on_needs_names(self):
        for args in (("on",), ("on", "all"), ("on", "nope")):
            with self.subTest(args):
                self.script("guards.py", *args, code=1)
                self.assertFalse(self.settings.exists())

    def test_on_keeps_everything_else_and_backs_up_first(self):
        self.settings_file(self.MINE)
        before = self.settings.read_bytes()
        self.script("guards.py", "on", *GUARDS)
        after = self.load()
        for key in ("model", "note", "permissions"):
            self.assertEqual(after[key], self.MINE[key])
        self.assertIn(self.MINE["hooks"]["PreToolUse"][0], after["hooks"]["PreToolUse"])
        self.assertEqual(after["hooks"]["Notification"], self.MINE["hooks"]["Notification"])
        self.assertIn("Café", self.settings.read_text(encoding="utf-8"))
        backups = list(self.config.glob("settings.json.backup-*"))
        self.assertEqual([b.read_bytes() for b in backups], [before])

    def test_on_twice_adds_nothing_new(self):
        self.script("guards.py", "on", "read-once")
        first = self.load()
        self.script("guards.py", "on", "read-once")
        self.assertEqual(self.load(), first)

    def test_off_puts_settings_back_as_they_were(self):
        self.settings_file(self.MINE)
        self.script("guards.py", "on", *GUARDS)
        self.script("guards.py", "off", "read-once")
        self.assertNotIn("read_once.py", json.dumps(self.load()))
        self.assertIn("danger_guard.py", json.dumps(self.load()))
        self.script("guards.py", "off", "all")
        self.assertEqual(self.load(), self.MINE)
        self.assertFalse(self.bin.exists())

    def test_off_keeps_changes_made_since(self):
        self.script("guards.py", "on", "danger-guard")
        data = self.load()
        data["theme"] = "dark"
        self.settings_file(data)
        self.script("guards.py", "off", "all")
        self.assertEqual(self.load(), {"theme": "dark"})

    def test_broken_settings_are_left_alone(self):
        for text in ('{"model": "opus",}', "[1, 2]", '{"hooks": []}', '{"hooks": {"PreToolUse": {}}}'):
            with self.subTest(text):
                self.settings_file(text)
                out = self.script("guards.py", "on", "danger-guard", code=1)
                self.assertIn("nothing was changed", out.lower())
                self.assertEqual(self.settings.read_text(encoding="utf-8"), text)

    def test_project_option_uses_the_private_project_file(self):
        self.script("guards.py", "on", "danger-guard", "--project", self.project)
        local = json.loads((self.project / ".claude" / "settings.local.json").read_text(encoding="utf-8"))
        self.assertIn("danger_guard.py", json.dumps(local))
        self.assertFalse(self.settings.exists())

    def test_turning_off_one_place_keeps_scripts_the_other_still_uses(self):
        self.script("guards.py", "on", "danger-guard")
        self.script("guards.py", "on", "danger-guard", "--project", self.project)
        self.script("guards.py", "off", "all", "--project", self.project)
        self.assertTrue((self.bin / "danger_guard.py").is_file())

    def test_prove_runs_every_guard_that_is_on(self):
        self.script("guards.py", "on", *(g for g in GUARDS if GIT or g != "secret-guard"))
        before = self.settings.read_bytes()
        out = self.script("guards.py", "prove")
        self.assertEqual(out.count("WORKS"), 5 if GIT else 4, out)
        self.assertNotIn("FAILED", out)
        self.assertEqual(self.settings.read_bytes(), before)

    def test_prove_notices_a_broken_guard(self):
        self.script("guards.py", "on", "danger-guard")
        (self.bin / "danger_guard.py").write_text("raise SystemExit(0)\n", encoding="utf-8")
        self.assertIn("FAILED", self.script("guards.py", "prove", code=1))

    def test_status(self):
        self.assertNotIn("ON", self.script("guards.py", "status"))
        self.script("guards.py", "on", "proof-guard")
        out = self.script("guards.py", "status")
        self.assertRegex(out, r"proof-guard\s+ON")
        self.assertRegex(out, r"read-once\s+off")

    def fire_installed(self, payload):
        h = self.handlers("PreToolUse")[0]
        self.assertTrue(os.path.isabs(h["command"]))
        return subprocess.run([h["command"], *h["args"]], input=json.dumps(payload).encode(), capture_output=True,
                              env=self.env, cwd=str(self.project), timeout=30)

    def test_a_deleted_or_broken_script_never_blocks(self):
        """Python exits 2 when its script is missing, and exit 2 means "block" to Claude Code."""
        self.script("guards.py", "on", "danger-guard")
        payload = {"hook_event_name": "PreToolUse", "tool_name": "Bash", "cwd": str(self.project),
                   "tool_input": {"command": "git push --force"}}
        self.assertIn(b"deny", self.fire_installed(payload).stdout)
        script = self.bin / "danger_guard.py"
        for broken in ("def oops(:\n", "import not_a_real_module\n", "raise SystemExit(2)\n", None):
            with self.subTest(broken):
                script.unlink() if broken is None else script.write_text(broken, encoding="utf-8")
                p = self.fire_installed(payload)
                self.assertNotIn(p.returncode, (0, 2))
                self.assertEqual(p.stdout, b"")
                self.assertTrue(p.stderr)

    def test_installing_the_plugin_switches_nothing_on(self):
        hooks = (PLUGIN / "hooks" / "hooks.json").read_text(encoding="utf-8")
        for guard in GUARDS:
            self.assertNotIn(guard.replace("-", "_"), hooks)
        front = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---")[1]
        self.assertNotIn("hooks:", front)


# ------------------------------------------------------------------------------------------- health check

class TestHealthCheck(Base):
    def setUp(self):
        super().setUp()
        self.claude = self.project / ".claude"

    def skill(self, folder, text, base=None):
        return self.write(f"skills/{folder}/SKILL.md", text, base or self.claude)

    def agent(self, name, text, base=None):
        return self.write(f"agents/{name}.md", text, base or self.claude)

    def check(self, code=None, *args):
        return self.script("health_check.py", "--project", self.project, *args, code=code)

    def test_a_healthy_setup(self):
        self.write("CLAUDE.md", "Use plain words.\n")
        self.skill("quotes", "---\nname: quotes\ndescription: Writes repair quotes.\n---\nSteps\n")
        self.agent("upholsterer", '---\nname: upholsterer\ndescription: "Use for fabric jobs: chairs."\n---\nYou\n')
        self.write("hooks/ok.sh", "exit 0\n", self.claude)
        self.write("settings.json", json.dumps({"hooks": {"Stop": [{"hooks": [
            {"type": "command", "command": "sh \"$CLAUDE_PROJECT_DIR/.claude/hooks/ok.sh\""},
            {"type": "command", "command": "npm run lint"}]}]}}), self.claude)
        self.assertIn("0 to fix, 0 to look at", self.check(0))

    def test_long_claude_md(self):
        self.write("CLAUDE.md", "rule\n" * 250)
        self.assertRegex(self.check(0), r"LOOK\s+.*CLAUDE\.md.*250 lines")

    def test_broken_files(self):
        self.skill("no-front", "# Just text\n")
        self.skill("open-front", "---\nname: open-front\n# never closed\n")
        self.skill("bad-colon", "---\nname: bad-colon\ndescription: Use for this: and that\n---\nx\n")
        (self.claude / "skills" / "empty").mkdir()
        self.agent("nameless", "---\ndescription: Does things\n---\nx\n")
        self.agent("wordless", "---\nname: wordless\n---\nx\n")
        out = self.check(1)
        for name in ("no-front", "open-front", "bad-colon", "empty", "nameless", "wordless"):
            self.assertIn(name, out)

    def test_block_descriptions_are_fine(self):
        self.skill("folded", "---\nname: folded\ndescription: >-\n  Use for this: and\n  that.\n"
                             "allowed-tools:\n  - Read\n---\nx\n")
        self.assertIn("0 to fix, 0 to look at", self.check(0))

    def test_missing_hook_files(self):
        self.write("settings.json", json.dumps({"hooks": {
            "PreToolUse": [{"matcher": "Bash", "hooks": [{
                "type": "command", "command": "python", "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/gone.py"]}]}],
            "Stop": [{"hooks": [{
                "type": "command", "command": "bash ~/.claude/hooks/lost.sh --key PRIVATE-WORDS"}]}]}}), self.claude)
        out = self.check(1)
        self.assertIn("gone.py", out)
        self.assertIn("lost.sh", out)
        self.assertNotIn("PRIVATE-WORDS", out)

    def test_broken_settings_file(self):
        self.write("settings.json", "{oops", self.claude)
        self.assertRegex(self.check(1), r"FIX\s+.*settings\.json")

    def test_duplicate_names(self):
        self.agent("one", "---\nname: finisher\ndescription: a\n---\nx\n")
        self.agent("two", "---\nname: finisher\ndescription: b\n---\nx\n")
        self.skill("quotes", "---\nname: quotes\ndescription: a\n---\nx\n")
        self.skill("quotes", "---\nname: quotes\ndescription: a\n---\nx\n", self.home / ".claude")
        out = self.check(1)
        self.assertRegex(out, r"FIX\s+.*finisher")
        self.assertRegex(out, r"LOOK\s+.*quotes")

    def test_plugin_folder(self):
        plug = self.tmp / "plug"
        self.agent("a", "---\nname: a\n---\nx\n", plug)
        self.write("hooks/hooks.json", json.dumps({"hooks": {"Stop": [{"hooks": [
            {"type": "command", "command": "sh \"${CLAUDE_PLUGIN_ROOT}/hooks/gone.sh\""}]}]}}), plug)
        out = self.check(1, "--plugin", plug)
        self.assertIn("gone.sh", out)
        self.assertIn("no description", out)

    def test_finds_switched_on_guards(self):
        self.script("guards.py", "on", "danger-guard")
        self.assertIn("0 to fix", self.check(0))
        (self.home / ".claude" / "guardrails" / "bin" / "danger_guard.py").unlink()
        self.assertIn("danger_guard.py", self.check(1))

    def test_changes_nothing(self):
        self.write("CLAUDE.md", "x\n")
        before = {p: p.stat().st_mtime_ns for p in self.tmp.rglob("*")}
        self.check(0)
        self.assertEqual(before, {p: p.stat().st_mtime_ns for p in self.tmp.rglob("*")})


# ------------------------------------------------------------------------------------------- usage report

class TestUsageReport(Base):
    def chat(self, where, ids, out=10, stamp="2030-01-01T00:00:00.000Z", **extra):
        rows = [{"type": "user", "timestamp": stamp, "message": {"content": "PRIVATE-WORDS"}}]
        for i in ids:
            for part in (1, out):      # Claude Code writes one line per piece of a message, all with the same id
                rows.append({"type": "assistant", "timestamp": stamp, "message": {
                    "id": i, "model": "m", "content": [{"type": "text", "text": "PRIVATE-WORDS"}],
                    "usage": {"input_tokens": 1, "cache_creation_input_tokens": 100, "cache_read_input_tokens": 1000,
                              "output_tokens": part}}, **extra})
        path = self.home / ".claude" / "projects" / where
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")

    def report(self, *args):
        return json.loads(self.script("usage_report.py", "--json", *(args or ("--days", "0"))))

    def test_totals_count_each_message_once(self):
        self.chat("shop/a.jsonl", ["m1", "m2"])
        self.assertEqual(self.report()["total"], {"chats": 1, "helpers": 0, "messages": 2, "input": 2,
                                                  "cache_write": 200, "cache_read": 2000, "output": 20,
                                                  "total": 2222})

    def test_splits_by_project_and_by_helper(self):
        self.chat("shop/a.jsonl", ["m1"])
        self.chat("shop/a/subagents/agent-1.jsonl", ["h1", "h2"], isSidechain=True)
        self.chat("books/b.jsonl", ["m2"])
        r = self.report()
        self.assertEqual(r["projects"]["shop"]["main"]["messages"], 1)
        self.assertEqual(r["projects"]["shop"]["helpers"]["messages"], 2)
        self.assertEqual(r["projects"]["books"]["main"]["messages"], 1)
        self.assertEqual(r["total"]["chats"], 2)
        self.assertEqual(r["total"]["helpers"], 1)

    def test_a_branched_chat_is_not_counted_twice(self):
        self.chat("shop/a.jsonl", ["m1", "m2"])
        self.chat("shop/b.jsonl", ["m1", "m2", "m3"])
        self.assertEqual(self.report()["total"]["messages"], 3)

    def test_days(self):
        self.chat("shop/old.jsonl", ["m1"], stamp="2001-01-01T00:00:00.000Z")
        self.chat("shop/new.jsonl", ["m2"], stamp="2090-01-01T00:00:00.000Z")
        self.assertEqual(self.report("--days", "7")["total"]["messages"], 1)

    def test_never_prints_content(self):
        self.chat("shop/a.jsonl", ["m1"])
        with open(self.home / ".claude" / "projects" / "shop" / "a.jsonl", "a", encoding="utf-8") as fh:
            fh.write("PRIVATE-WORDS not json\n")
        for args in (("--days", "0"), ("--days", "0", "--json")):
            out = self.script("usage_report.py", *args)
            self.assertNotIn("PRIVATE-WORDS", out)
            self.assertIn("shop", out)
        self.assertEqual(self.report()["unreadable_lines"], 1)

    def test_nothing_to_report(self):
        self.assertIn("No chats found", self.script("usage_report.py"))

    def days_ago(self, n):
        import datetime
        return (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=n)).strftime("%Y-%m-%dT%H:%M:%S.000Z")

    def compare(self, *args, code=0):
        return json.loads(self.script("usage_report.py", "--compare", "--json", *args, code=code))

    def test_compare_flags_a_spike(self):
        self.chat("shop/old.jsonl", ["a1"], stamp=self.days_ago(10))            # last week: 1 reply
        self.chat("shop/new.jsonl", ["b1", "b2", "b3"], stamp=self.days_ago(2))  # this week: 3 replies
        r = self.compare(code=1)
        self.assertEqual((r["this_week"], r["last_week"]), (3333, 1111))
        self.assertTrue(r["spike"])
        self.assertEqual(r["projects"]["shop"], {"this_week": 3333, "last_week": 1111})
        self.assertIn("SPIKE", self.script("usage_report.py", "--compare", code=1))

    def test_compare_quiet_week_is_not_a_spike(self):
        self.chat("shop/old.jsonl", ["a1", "a2"], stamp=self.days_ago(10))
        self.chat("shop/new.jsonl", ["b1", "b2", "b3"], stamp=self.days_ago(2))
        r = self.compare()                      # 1.5 times last week, under the default of 2
        self.assertFalse(r["spike"])
        self.assertEqual(self.compare("--spike-at", "1.2", code=1)["spike"], True)

    def test_compare_without_a_baseline_says_so(self):
        self.chat("shop/new.jsonl", ["b1"], stamp=self.days_ago(2))
        r = self.compare()
        self.assertFalse(r["spike"])
        self.assertTrue(r["no_baseline"])
        self.assertIn("No baseline", self.script("usage_report.py", "--compare"))

    def test_compare_never_prints_content(self):
        self.chat("shop/new.jsonl", ["b1"], stamp=self.days_ago(2))
        self.assertNotIn("PRIVATE-WORDS", self.script("usage_report.py", "--compare"))


if __name__ == "__main__":
    unittest.main()
