"""Puts the website together in the site folder. Run from the repo root:

    python website/build.py
    python -m http.server -d site

Every folder in src that has an about.json goes on the website.
"""

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEBSITE = ROOT / "website"
SRC = ROOT / "src"
SITE = ROOT / "site"


def find_projects():
    projects = []
    for about in sorted(SRC.glob("*/about.json")):
        folder = about.parent
        if not (folder / "main.py").is_file():
            raise SystemExit(f"src/{folder.name} has an about.json but no main.py")
        try:
            project = json.loads(about.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            raise SystemExit(f"src/{folder.name}/about.json has a mistake: {error}")
        for key in ("title", "author", "description"):
            if key not in project:
                raise SystemExit(f"src/{folder.name}/about.json has no {key}")
        projects.append({"folder": folder.name, **project})
    return projects


def main():
    projects = find_projects()

    shutil.rmtree(SITE, ignore_errors=True)
    shutil.copytree(
        WEBSITE, SITE, ignore=shutil.ignore_patterns("build.py", "__pycache__")
    )
    (SITE / "projects.json").write_text(json.dumps(projects), encoding="utf-8")

    code = SITE / "code"
    shutil.copytree(SRC, code, ignore=shutil.ignore_patterns("__pycache__"))
    shutil.make_archive(str(SITE / "code"), "zip", code)
    shutil.rmtree(code)

    print("On the website:", ", ".join(project["title"] for project in projects))


if __name__ == "__main__":
    main()
