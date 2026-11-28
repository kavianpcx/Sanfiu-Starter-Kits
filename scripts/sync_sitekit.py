"""Copy the common website settings and account app into each standalone kit."""

from pathlib import Path
from shutil import copyfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "shared" / "sitekit"


def sync_sitekit():
    for kit in (ROOT / "templates").glob("*/*"):
        for source in SOURCE.rglob("*"):
            if source.is_file() and "__pycache__" not in source.parts:
                target = kit / "sitekit" / source.relative_to(SOURCE)
                target.parent.mkdir(parents=True, exist_ok=True)
                copyfile(source, target)


if __name__ == "__main__":
    sync_sitekit()
