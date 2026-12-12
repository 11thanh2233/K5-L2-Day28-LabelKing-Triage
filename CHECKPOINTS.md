# Chặng và điểm tự kiểm · Day 28

Hai mốc cứng: phút 110 (tag `fixes-d28`, nộp `fixes.csv` một lần) và phút 135 (tag `nop-d28`).

| Khi nào | Bằng chứng cần có | Tự kiểm |
| --- | --- | --- |
| Phút 10 · T1 | `team.md` có vai, mã nhóm | `python check_setup.py` in “Sẵn sàng.” |
| Phút 30 · T2 | `metrics_repro.md`: v1 và v2, gộp và theo sequence, tử số / mẫu số | `python -m evalkit --metrics all --v1` và `python -m evalkit --metrics all` |
| Phút 45 · T3 | `slices.md`: ít nhất 4 lát, mỗi ô có a/b | `python -m evalkit --episodes sequence_0N` |
| Phút 90 · T4 | `triage.json` đủ 40 episode, mỗi `evidence` có số; `sample40.json` | `python -m evalkit --sample MA_NHOM`; trong `error_triage.html` không còn dấu “!” ở danh sách mẫu |
| Phút 110 · T5 | `fixes.csv` ≤ 30 dòng, không có dòng báo lỗi ở bảng sửa nhãn | `git tag fixes-d28 && git push origin fixes-d28` |
| Phút 135 · T6 | `report.md`, `decision.md`, `present.pdf` | `git status` sạch dữ liệu, rồi `git tag nop-d28 && git push origin nop-d28` |
| Phút 180 | 5 slide, exit ticket 3 câu | — |

`error_triage.html` kiểm định dạng thao tác sửa nhãn và bằng chứng không có số. Coach chấm nguyên nhân gốc, chất lượng bằng chứng và phần nhãn được khôi phục.
