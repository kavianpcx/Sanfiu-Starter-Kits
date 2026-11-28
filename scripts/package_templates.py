from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from sync_sitekit import ROOT, sync_sitekit


EXCLUDED_PARTS = {".git", ".venv", "__pycache__", "media", "staticfiles"}
EXCLUDED_NAMES = {".env", "db.sqlite3"}


def should_include(path: Path) -> bool:
    return (
        not any(part in EXCLUDED_PARTS for part in path.parts)
        and path.name not in EXCLUDED_NAMES
        and not path.name.endswith((".pyc", ".sqlite3-journal", ".sqlite3-wal", ".sqlite3-shm"))
    )


def main() -> None:
    sync_sitekit()
    output_dir = ROOT / "downloads"
    output_dir.mkdir(exist_ok=True)
    for kit in sorted((ROOT / "templates").glob("*/*")):
        archive = output_dir / f"{kit.name}.zip"
        with ZipFile(archive, "w", compression=ZIP_DEFLATED) as zipped:
            for source in sorted(kit.rglob("*")):
                relative = source.relative_to(kit.parent)
                if source.is_file() and should_include(relative):
                    member = ZipInfo(relative.as_posix())
                    member.compress_type = ZIP_DEFLATED
                    member.external_attr = (0o100644 << 16)
                    zipped.writestr(member, source.read_bytes())
        print(f"Created {archive.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
