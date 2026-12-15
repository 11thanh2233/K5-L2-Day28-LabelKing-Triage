# Báo cáo gửi đội mô hình — Nhóm LabelKing

Một trang. Chỉ ghi số tổng hợp; không dán ảnh, nhãn hay số liệu từng hộp của dữ liệu VinFast.

## Kết luận ngắn (2 câu)

Số của đội mô hình đúng, nhưng kết luận "do nhãn" thì không: v2 mất 245 hộp mà v1 khớp được, không khớp thêm hộp nào, và 208/245 hộp mất là người đi bộ (recall class 5 từ 84,5% xuống 44,3%). Nhãn, cảm biến và quy trình đều có lỗi thật, nhưng chúng kéo v1 và v2 xuống như nhau, nên v2 cần làm lại phần người đi bộ, kích thước xe buýt và liên kết track trước khi phát hành.

## Suy giảm recall và phân loại nguyên nhân

Recall gộp v1 = 83,38% (5683 / 6816), v2 = 79,78% (5438 / 6816). Chênh lệch = 3,59 điểm phần trăm, tức 245 TP. Kết quả giữ nguyên ở IoU 0,1 (−3,60) và 0,5 (−3,51).

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số |
| --- | --- | --- |
| MDL | 24 | 40 |
| LBL | 3 | 40 |
| SNS | 12 | 40 |
| PRC | 1 | 40 |

Mẫu 40 không đại diện cho tổng 1009 episode: công cụ ưu tiên tối đa 24 episode id/cls/yaw/size (mẫu có 24, trong khi toàn bộ chỉ có 191/1009) rồi tới miss/fp dài ≥ 3 frame. Vì vậy tỉ lệ 24/40 MDL không dùng để ước lượng phần chênh lệch.

Cách quy phần chênh lệch mà nhóm dùng là so cùng hộp nhãn, cùng frame giữa hai bản, trên cả 6816 hộp chứ không trên mẫu. 245 hộp v1 khớp mà v2 không khớp: 208 người đi bộ có điểm, 21 xe con, 14 xe hai bánh, 2 hộp dưới 8 điểm. Không hộp nào trong số đó nằm ở cung mất điểm, đoạn nhãn lệch frame hay track nhãn ma; các vùng đó có Δ = 0 (82/559, 9/118, 0/45 ở cả hai bản). Phần chênh lệch quy được cho LBL, SNS và PRC vì thế bằng 0 trong giới hạn của phép so này. Giả định còn lại: v1 và v2 được chấm trên cùng bộ nhãn đã có lỗi, nên một lỗi nhãn chỉ làm hại v2 mà không hại v1 sẽ không lộ ra. Sau khi áp 30 thao tác sửa lên một bản sao, chênh lệch vẫn là 245 TP (v1 5683/6771, v2 5438/6771), nên phần nhãn sửa được không đổi kết luận.

## Căn cứ sửa nhãn

`ket-qua/fixes.csv` có 30 dòng, đã kiểm theo thứ tự như bảng sửa trong `error_triage.html` (không dòng nào báo lỗi). Không dòng nào lấy giá trị từ dự đoán: dự đoán chỉ dùng để tìm chỗ nghi, còn giá trị sửa lấy từ điểm LiDAR, chính track nhãn hoặc trung vị của 4597 hộp nhãn class 1.

| Dòng | Thao tác | Căn cứ đã đo |
| --- | --- | --- |
| 1–9 | `delete_label` 9 track ma (seq01 L1174, L1291, L1414; seq04 L1201, L1347, L1365; seq05 L1215, L1223, L1582) | Cả 5 frame đều 0 điểm ở 12–43 m, ngoài mọi cung mất điểm; l, w, h giữ nguyên tới 2 chữ số suốt track (nhãn thật dao động 0,1–0,3 m); không bản nào có dự đoán trong hộp |
| 10–12 | `set_class` 1 cho seq01 L1116, L1196; seq05 L1199 | Nhãn ghi class 2 nhưng kích thước 4,19–4,44 × 1,69–1,80 × 1,40–1,58 m, sát trung vị class 1 (4,42 × 1,80 × 1,55) và thấp hơn p10 chiều cao class 2 (1,83 m) |
| 13–18 | `set_size` seq01 L1111, L1294; seq04 L1348, L1351; seq05 L1305, L1420 | Cả ba chiều cùng phóng khoảng 1,26–1,31 lần so với trung vị class 1. Giá trị mới = trung vị của track chia hệ số đó. Kiểm lại bằng độ trải điểm BEV ở frame có ≥ 60 điểm: L1294 4,50 m, L1348 3,83 m, L1351 3,73 m |
| 19 | `split` seq04 L1330 tại f28 | Từ f27 sang f28 tâm hộp lệch ngang 14 m trong 1 s, hướng đổi 180° ở f29; một track đang chứa hai vật |
| 20–23 | `split` seq01 L1324, L1329 tại f38 rồi `merge` chéo (30021 vào L1324, 30020 vào L1329) | Hai xe hai bánh đổi ID cho nhau ở f38. Bước chuyển đã bù chuyển động xe thu: theo nhãn hiện tại có bước 7,6 m chen giữa các bước 2,3–3,9 m; đổi chéo thì bước lớn nhất còn 3,9 m |
| 24–30 | `set_yaw` seq05 L1424 f31–35, L1426 f32–33 | L1424 hướng 267°–270° ở f29–30 rồi lật sang 77°–88° khi xe đứng yên (1,0 m/s sau bù). Hướng mới = hướng nhãn cũ + 180°, không chép hướng dự đoán |

Đo trên bản sao đã sửa: episode của v1 giảm từ 806 xuống 782 (size 6 → 0, id 55 → 50, cls 14 → 11), IDSW v1 49 → 46. Chưa sửa được (ghi thành khuyến nghị): nhãn thiếu ở seq01 f18–23 trước L1273 (xe tới 2393 điểm, cả hai bản đều thấy); seq05 L1423/L1427 đổi ID ở f33; các frame còn lật hướng của L1426 f34, seq01 L1121, L1244, seq04 L1378; hai cặp nhãn trùng một vật ở seq01 (L1339/L1350, L1385/L1404) với class khác nhau. Phần chất lượng nhãn khôi phục sẽ ghi khi coach trả kết quả.

## Phát hiện

| # | Nguyên nhân gốc | Bằng chứng (số) | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | MDL: v2 bỏ sót người đi bộ | Class 5: 441/522 → 231/522. Người đi bộ ≥ 30 điểm ở vùng dữ liệu sạch: 95,9% → 25,7% (213/222 → 57/222). 208/245 hộp mất thuộc class 5. Trong mẫu: 01-miss-L1292-26, 02-miss-L1188-9, 02-miss-L1313-37, 04-id-L1259-25 | Kiểm lại dữ liệu huấn luyện và ngưỡng score class 5 của v2; không phát hành khi recall class 5 còn dưới mức v1 | 1 |
| 2 | MDL: v2 liên kết track kém hơn | IDSW 49 → 94 (đếm liền kề 27 → 51). 12 episode id trong mẫu mà v1 giữ đúng ID, phần lớn là hai vật gặp nhau hoặc đỗ cạnh nhau | So bộ liên kết của v1 và v2 trên các cặp vật cách nhau < 6 m | 2 |
| 3 | MDL: v2 co chiều dài xe buýt và sinh hộp ảo | 30 episode size class 3 ở v2, 0 ở v1; tỉ lệ dài v2/nhãn ≈ 0,62 trong cả 6 episode size của mẫu. 52 FP 0 điểm ở v2, 0 ở v1. 7 episode yaw xe hai bánh ở v2, 0 ở v1 | Kiểm phần hồi quy kích thước theo class của v2; lọc hộp không có điểm LiDAR | 2 |
| 4 | SNS: mất trọn cung ~120° | 4 khối 13–15 frame (seq01 f40–54, seq03 f38–50, seq04 f10–24, seq05 f38–52); 559 hộp nhãn trong cung, recall 14,7% ở cả hai bản | Thêm kiểm độ phủ góc vào bước nhận dữ liệu; loại các frame này khỏi bộ đánh giá hoặc báo riêng | 3 |
| 5 | PRC: nhãn lệch 1 frame sau khoảng đứt | seq03 f22–30: khoảng cách trung vị nhãn → dự đoán gần nhất 4,6–19,3 m cùng frame, 0,10–0,23 m so với frame k+1; recall 9/118 ở cả hai bản | Gán lại nhãn f22–30 theo timestamp; thêm kiểm khớp timestamp sau mỗi khoảng đứt | 3 |
| 6 | LBL: lỗi nhãn rải rác | 9 track ma (45 hộp), 3 track sai class, 6 track phóng kích thước, 2 cặp đổi ID, 1 track chứa hai vật, 5 track lật hướng, 1 đoạn thiếu nhãn 6 frame | Đã sửa 30 thao tác; phần còn lại cần thêm thao tác "thêm hộp" và vòng QC thứ hai | 4 |

## Recall có trọng số theo class

Trọng số: class 4 (xe hai bánh) và class 5 (người đi bộ) = 2; class 1, 2, 3 = 1. Lý do: hai nhóm này dễ bị thương nhất khi bị bỏ sót và có ít hộp hơn (1842/6816), nên recall thường che mất chúng. Dùng cùng trọng số và cùng cách khớp cho hai bản.

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số |
| --- | --- | --- | --- |
| v1 | 7231 | 8658 | 83,52% |
| v2 | 6762 | 8658 | 78,10% |

Chênh lệch có trọng số là −5,42 điểm, lớn hơn −3,59 điểm của recall thường, vì phần mất của v2 dồn vào người đi bộ. Thử bộ trọng số khác (class 5 = 3, class 4 = 2, class 3 = 1,5) cho −7,33 điểm; kết luận không đổi theo hướng. IDSW báo riêng: v1 49, v2 94 lần đổi ID (66 trong số 94 ở xe con, 11 ở xe hai bánh, 7 ở người đi bộ, 10 ở class 2).

## Quyết định: Rework — điều kiện: recall class 5 của v2 ≥ 84,5% (441/522) và IDSW ≤ 49 trên cùng 5 sequence và cùng giao thức, đo lại sau khi áp `fixes.csv`.

Chi tiết trong `ket-qua/decision.md`.
