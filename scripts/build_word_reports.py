"""Build all 15 unified Word (.docx) lab reports for SaparTravel into docs/word_reports/."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.word_reports.content_01_05 import (
    build_lz01,
    build_lz02,
    build_lz03,
    build_lz04,
    build_lz05,
)
from scripts.word_reports.content_06_10 import (
    build_lz06,
    build_lz07,
    build_lz08,
    build_lz09,
    build_lz10,
)
from scripts.word_reports.content_11_15 import (
    build_full_features_doc,
    build_lz11,
    build_lz12,
    build_lz13,
    build_lz14,
    build_lz15,
)


def main() -> None:
    out_dir = ROOT / "docs" / "word_reports"
    out_dir.mkdir(parents=True, exist_ok=True)
    builders = [
        build_lz01,
        build_lz02,
        build_lz03,
        build_lz04,
        build_lz05,
        build_lz06,
        build_lz07,
        build_lz08,
        build_lz09,
        build_lz10,
        build_lz11,
        build_lz12,
        build_lz13,
        build_lz14,
        build_lz15,
    ]
    generated = []
    for builder in builders:
        path = builder(out_dir)
        generated.append(path)
        print(f"Built {path.name} ({path.stat().st_size:,} bytes)")
    print(f"Total Word reports generated: {len(generated)}")
    extra_doc = build_full_features_doc(ROOT / "docs" / "FULL_42_FEATURES_LIST.docx")
    print(f"Built extra registry {extra_doc.name} ({extra_doc.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
