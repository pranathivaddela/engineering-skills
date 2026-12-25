"""Copy reviewed skill folders into a project or personal skills directory."""
import argparse
from pathlib import Path
import shutil

SOURCE = Path(__file__).resolve().parent / "skills"
LOCATIONS = {"codex": ".agents/skills", "claude": ".claude/skills"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("client", choices=[*LOCATIONS, "both"])
    parser.add_argument("names", nargs="+", help="skill names, or all")
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--project", type=Path, help="existing project root")
    scope.add_argument("--personal", action="store_true", help="install under your home")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    root = (Path.home() if args.personal else args.project.expanduser()).resolve()
    if not root.is_dir():
        parser.error("project must be an existing directory")
    available = {p.name: p for p in SOURCE.iterdir() if (p / "SKILL.md").is_file()}
    names = sorted(available) if args.names == ["all"] else sorted(set(args.names))
    clients = LOCATIONS if args.client == "both" else [args.client]
    plan = []
    for name in names:
        if name not in available:
            parser.error(f"unknown skill {name}")
        source = available[name]
        if source.is_symlink() or any(p.is_symlink() for p in source.rglob("*")):
            parser.error(f"unexpected symlink in {source}")
        for client in clients:
            dest = root / LOCATIONS[client] / name
            if dest.exists() or dest.is_symlink():
                parser.error(f"refusing to overwrite {dest}")
            if dest.parent.resolve() != dest.parent:
                parser.error(f"destination contains a symlink {dest.parent}")
            plan.append((source, dest))
    for source, dest in plan:
        print(dest)
        if not args.dry_run:
            shutil.copytree(source, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))


if __name__ == "__main__":
    main()
