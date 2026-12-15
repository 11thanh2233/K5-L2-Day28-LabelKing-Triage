# Tái lập số liệu — Nhóm LabelKing

Người giữ tệp: Võ Duy Thành (P1). Gói dữ liệu đặt ở `data/` nên mọi lệnh chạy với `D28_PACK=data` (hoặc `--pack data`), không sửa evalkit.

Lệnh đã chạy (dán nguyên văn):

```
python check_setup.py --pack data
python -m evalkit --metrics all --v1 --pack data
python -m evalkit --metrics all --pack data
python -m evalkit --metrics all --v1 --pack data --iou 0.5
python -m evalkit --metrics all --pack data --iou 0.5
python -m evalkit --metrics all --v1 --pack data --iou 0.1
python -m evalkit --metrics all --pack data --iou 0.1
python -m evalkit --metrics all --v1 --pack data --consecutive-idsw
python -m evalkit --metrics all --pack data --consecutive-idsw
```

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83,4% | 83,38% | 0 | 5683 / 6816 | Khớp. Cùng giao thức: BEV IoU ≥ 0,3, tham lam, không xét class, cộng tử và mẫu trước khi chia |
| Recall | v2 | 79,8% | 79,78% | 0 | 5438 / 6816 | Khớp |
| Precision | v1 | 96,8% | 96,83% | 0 | 5683 / 5869 | Khớp |
| Precision | v2 | 95,9% | 95,86% | 0 | 5438 / 5673 | Khớp |
| IDSW | v1 | 49 | 49 | 0 | 49 lần đổi pred ID trên các track nhãn | Đếm mọi lần pred ID của lần khớp khác lần khớp trước, kể cả khi giữa hai lần có frame không khớp |
| IDSW | v2 | 94 | 94 | 0 | 94 lần | Như trên |
| Frag | v1 | 207 | 207 | 0 | tổng (số đoạn khớp liên tiếp − 1) trên các track nhãn | Khớp |
| Frag | v2 | 225 | 225 | 0 | như trên | Khớp |

Recall = TP / số hộp nhãn. Precision = TP / số hộp dự đoán. Hai bản dùng cùng 6816 hộp nhãn, nên chênh lệch recall là 245 TP: 5683 − 5438 = 245, tức 3,59 điểm phần trăm.

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1450 | 1431 | 86,1% | 98,7% | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91,5% | 100,0% | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75,2% | 86,4% | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78,1% | 98,7% | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85,8% | 98,8% | 9 | 41 |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1378 | 1350 | 81,2% | 98,0% | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86,3% | 98,9% | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71,4% | 85,1% | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75,3% | 97,5% | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84,2% | 98,1% | 16 | 43 |

Cả 5 sequence đều giảm recall từ v1 sang v2 (từ −1,7 điểm ở sequence_05 đến −5,2 điểm ở sequence_02). Không có sequence nào kéo cả kết quả gộp. Số theo sequence khớp từng ô với `model_report.json`.

## Giao thức đã kiểm

- Ngưỡng IoU: 0,3 trên BEV (bỏ z và h), hộp xoay, cắt đa giác Sutherland–Hodgman.
- Cách khớp: tham lam theo IoU giảm dần trong từng frame; mỗi hộp nhãn và mỗi hộp dự đoán dùng tối đa một lần.
- Có xét class không: không. Lệch class chỉ hiện ra ở episode `cls`, không làm giảm recall.
- Cách gộp sequence: cộng TP, số hộp nhãn và số hộp dự đoán của 5 sequence rồi mới chia. Trung bình recall theo sequence sẽ cho v1 83,34% và v2 79,68%, lệch chưa tới 0,1 điểm so với cách gộp đúng, nên cách gộp không giải thích được gì ở bộ dữ liệu này.
- Nếu có số không khớp công bố: không có ô nào lệch. Đã thử thay đúng một yếu tố mỗi lần để xem kết luận có nhạy không:

| Phép thử | v1 recall | v2 recall | Δ recall | v1 precision | v2 precision | IDSW v1 → v2 | Frag v1 → v2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| IoU 0,3 (công bố) | 83,38% (5683/6816) | 79,78% (5438/6816) | −3,59 | 96,83% | 95,86% | 49 → 94 | 207 → 225 |
| IoU 0,5 | 82,13% (5598/6816) | 78,62% (5359/6816) | −3,51 | 95,38% (5598/5869) | 94,47% (5359/5673) | 48 → 92 | 221 → 233 |
| IoU 0,1 | 83,69% (5704/6816) | 80,09% (5459/6816) | −3,60 | 97,19% (5704/5869) | 96,23% (5459/5673) | 51 → 96 | 204 → 222 |
| IoU 0,3 + `--consecutive-idsw` | như dòng đầu | như dòng đầu | — | — | — | 27 → 51 | 207 → 225 |

Kết luận đo: chênh lệch recall v1 → v2 nằm trong khoảng 3,5–3,6 điểm ở cả ba ngưỡng IoU, nên nó không phải do chọn ngưỡng. IDSW gần gấp đôi dù đếm kiểu nào (49 → 94 khi đếm mọi lần đổi, 27 → 51 khi chỉ đếm lần đổi ở frame liền kề). Như vậy đội mô hình báo đúng số, nhưng số chưa trả lời câu hỏi nguyên nhân; phần đó nằm ở `slices.md` và báo cáo nhóm.
