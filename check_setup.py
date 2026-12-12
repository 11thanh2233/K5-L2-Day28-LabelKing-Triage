#!/usr/bin/env python3
"""Kiểm Python, numpy, evalkit và gói student_pack của Day 28."""

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
SEQS = [f"sequence_0{i}" for i in range(1, 6)]
SEQ_FILES = ("labels.csv", "predictions.csv", "predictions_v1.csv", "support.csv", "ego.json", "bev_points.js")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pack", type=Path, default=ROOT / "student_pack",
                        help="thư mục student_pack (mặc định: student_pack/ trong repo)")
    args = parser.parse_args()
    if sys.version_info < (3, 10):
        parser.exit(1, "Cần Python 3.10 trở lên.\n")
    problems = []
    try:
        import numpy  # noqa: F401
    except ImportError:
        problems.append("thiếu numpy: python -m pip install -r requirements.txt")
    else:
        sys.path.insert(0, str(ROOT))
        try:
            import evalkit  # noqa: F401
        except Exception as exc:  # noqa: BLE001
            problems.append(f"không nạp được evalkit: {exc}")
    pack = args.pack
    if not (pack / "model_report.json").is_file():
        problems.append(f"{pack} thiếu model_report.json: giải nén gói coach để student_pack/ nằm cạnh error_triage.html")
    else:
        try:
            json.loads((pack / "model_report.json").read_text(encoding="utf-8"))
        except ValueError as exc:
            problems.append(f"model_report.json hỏng: {exc}")
        if not (pack / "triage_data.js").is_file():
            problems.append("thiếu student_pack/triage_data.js: error_triage.html sẽ không mở được dữ liệu")
        for s in SEQS:
            missing = [f for f in SEQ_FILES if not (pack / s / f).is_file()]
            if missing:
                problems.append(f"{s} thiếu {', '.join(missing)}")
        odd = [p.name for p in pack.rglob("*") if any(k in p.name.lower() for k in ("coach", "truth", "gold"))]
        if odd:
            problems.append(f"gói có tệp lạ ({', '.join(sorted(odd)[:3])}): dừng lại và báo coach")
    for issue in problems:
        print(f"✗ {issue}", file=sys.stderr)
    if problems:
        sys.exit(1)
    print("Sẵn sàng.")


if __name__ == "__main__":
    main()
