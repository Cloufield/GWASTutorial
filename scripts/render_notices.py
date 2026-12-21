"""Publish the repository notices with a link to the plain-text MIT license."""
from pathlib import Path
from shutil import copyfile

ROOT = Path(__file__).resolve().parents[1]

if __name__ == "__main__":
    docs = ROOT / "docs"
    copyfile(ROOT / "LICENSE", docs / "LICENSE.txt")
    notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
    (docs / "THIRD_PARTY_NOTICES.md").write_text(
        notices.replace("](LICENSE)", "](LICENSE.txt)"), encoding="utf-8"
    )

# Correction 2026-12-21 Publish local copies from the original license and notices.
