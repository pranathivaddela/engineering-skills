import csv
import io
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import tempfile
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


def run(*args):
    return subprocess.run([sys.executable, *args], text=True, capture_output=True)


class Collection(unittest.TestCase):
    def test_portable_skills(self):
        for folder in SKILLS.iterdir():
            if folder.name.startswith("."):
                continue
            with self.subTest(skill=folder.name):
                text = (folder / "SKILL.md").read_text()
                start, header, body = text.split("---\n", 2)
                self.assertEqual(start, "")
                metadata = yaml.safe_load(header)
                self.assertEqual(set(metadata), {"name", "description"})
                self.assertEqual(metadata["name"], folder.name)
                self.assertRegex(folder.name, "^[a-z0-9]+(-[a-z0-9]+)*$")
                self.assertLessEqual(len(folder.name), 64)
                self.assertTrue(0 < len(metadata["description"].strip()) <= 1024)
                self.assertTrue(body.strip())
                ui = yaml.safe_load((folder / "agents/openai.yaml").read_text())["interface"]
                self.assertIn("$" + folder.name, ui["default_prompt"])
                self.assertIn(f"(skills/{folder.name}/SKILL.md)", (ROOT / "README.md").read_text())
                for link in re.findall(r"\]\(([^)]+)\)", body):
                    resource = (folder / link).resolve()
                    self.assertIn(folder.resolve(), resource.parents)
                    self.assertTrue(resource.is_file(), link)

    def test_as_of_history(self):
        doc = (SKILLS / "audit-ml-training-data/references/as-of.md").read_text()
        query = doc.split("```sql\n")[1].split("```")[0]
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        self.assertEqual(db.execute(query).fetchall(),
                         [("d1", "ready"), ("d2", "held"), ("d3", "ready"),
                          ("d4", "pending"), ("d5", None)])

    def test_markdown_links(self):
        for doc in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text()):
                if not link.startswith("https://"):
                    dest = (doc.parent / link).resolve()
                    self.assertIn(ROOT, dest.parents)
                    self.assertTrue(dest.is_file(), f"{doc.name} links to {link}")

    def test_clean_install(self):
        with tempfile.TemporaryDirectory() as tmp:
            cmd = [ROOT / "install.py", "both", "all", "--project", tmp]
            self.assertEqual(run(*cmd, "--dry-run").returncode, 0)
            self.assertFalse(list(Path(tmp).iterdir()))
            result = run(*cmd)
            self.assertEqual(result.returncode, 0, result.stderr)
            for client in [".claude", ".agents"]:
                for src in SKILLS.rglob("*"):
                    if src.is_file() and src.suffix in {".md", ".yaml", ".py"}:
                        dest = Path(tmp) / client / "skills" / src.relative_to(SKILLS)
                        self.assertEqual(src.read_bytes(), dest.read_bytes())
            dest = Path(tmp) / ".agents/skills/select-decision-policy/SKILL.md"
            dest.write_text("local changes")
            self.assertNotEqual(run(*cmd).returncode, 0)
            self.assertEqual(dest.read_text(), "local changes")

    def test_selective_install_and_conflict_preflight(self):
        with tempfile.TemporaryDirectory() as tmp:
            name = "audit-ml-training-data"
            cmd = [ROOT / "install.py", "claude", name, "--project", tmp]
            result = run(*cmd)
            self.assertEqual(result.returncode, 0, result.stderr)
            installed = Path(tmp) / ".claude/skills"
            self.assertEqual([p.name for p in installed.iterdir()], [name])
            self.assertTrue((installed / name / "references/as-of.md").is_file())
            conflict = run(ROOT / "install.py", "both", "all", "--project", tmp)
            self.assertNotEqual(conflict.returncode, 0)
            self.assertFalse((Path(tmp) / ".agents").exists())
            self.assertEqual([p.name for p in installed.iterdir()], [name])

    def test_personal_install(self):
        import os
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, HOME=tmp, USERPROFILE=tmp)
            subprocess.run([sys.executable, ROOT / "install.py", "codex",
                            "rag-failure-triage", "--personal"],
                           check=True, env=env, capture_output=True)
            self.assertTrue((Path(tmp) / ".agents/skills/rag-failure-triage/SKILL.md").is_file())
            self.assertFalse((Path(tmp) / ".claude").exists())

    def test_invalid_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertNotEqual(run(ROOT / "install.py", "both", "../", "--project", tmp).returncode, 0)
            self.assertFalse(list(Path(tmp).iterdir()))


class Replay(unittest.TestCase):
    def replay(self, data, capacity="1"):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "cases.csv"
            source.write_text("period,id,score,label\n" + data)
            return run(SKILLS / "select-decision-policy/scripts/replay.py", source,
                       "--capacity", capacity, "--fp", "2", "--fn", "9",
                       "--thresholds", ".8", ".7", "--floor", ".2")

    def test_capacity_ties_and_floor(self):
        result = self.replay("A,b,.8,1\nA,a,.8,0\nA,c,.7,1\nB,d,.1,0\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = {r["policy"]: (r["loss"], r["worst_overflow"])
                for r in csv.DictReader(io.StringIO(result.stdout))}
        self.assertEqual(rows, {"none": ("18", "0"), "top-k": ("22", "0"),
                                ">=0.8": ("11", "1"), ">=0.7": ("2", "2"),
                                "top-k>=0.2": ("20", "0")})

    def test_zero_capacity_and_multiple_periods(self):
        result = self.replay("A,a,.8,1\nA,b,.9,0\nB,c,.8,1", capacity="0")
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = {r["policy"]: r for r in csv.DictReader(io.StringIO(result.stdout))}
        self.assertEqual(rows["top-k"]["actions"], "0")
        self.assertEqual(rows["top-k>=0.2"]["loss"], "18")
        self.assertEqual(rows[">=0.8"]["total_overflow"], "3")
        self.assertEqual(rows[">=0.8"]["worst_overflow"], "2")

    def test_invalid_cases(self):
        for data in ["", "A,a,.5,1\nB,a,.6,1", "A,a,NaN,1", "B,b,1,", "C,c,0,2"]:
            with self.subTest(data=data):
                self.assertNotEqual(self.replay(data).returncode, 0)
        self.assertNotEqual(self.replay("A,a,.1,1", "-1").returncode, 0)
