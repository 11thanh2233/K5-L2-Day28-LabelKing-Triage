# Cắt lát — Nhóm LabelKing

Người giữ tệp: Võ Duy Thành (P1). Mỗi ô ghi `tỉ lệ (tử/mẫu)`. Tập hộp nhãn và cách khớp giống hệt nhau cho v1 và v2 (BEV IoU ≥ 0,3, tham lam, không xét class); một hộp nhãn vào tử số khi `lab_match >= 0`. Khoảng cách là `hypot(x, y)` của tâm hộp nhãn. Số điểm lấy từ `support.csv`, dòng `src=label`, ghép theo frame và track ID. Δ là điểm phần trăm v2 − v1.

## Các lát bắt buộc

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Δ | Nhận xét |
| --- | --- | --- | --- | --- | --- |
| Tất cả | 5 sequence | 83,4% (5683/6816) | 79,8% (5438/6816) | −3,6 | Mốc so sánh |
| Khoảng cách 0–10 m | tâm hộp nhãn cách xe ego < 10 m | 92,3% (492/533) | 91,2% (486/533) | −1,1 | Gần xe gần như không đổi |
| Khoảng cách 10–20 m | 10 ≤ d < 20 | 89,2% (1044/1171) | 80,8% (946/1171) | −8,4 | Lát giảm mạnh nhất theo khoảng cách; bỏ class 5 ra thì chỉ còn −1,1 (924/1053 so với 936/1053) |
| Khoảng cách 20–30 m | 20 ≤ d < 30 | 84,8% (1077/1270) | 79,1% (1004/1270) | −5,7 | |
| Khoảng cách 30–50 m | 30 ≤ d < 50 | 83,2% (1985/2386) | 80,4% (1919/2386) | −2,8 | |
| Khoảng cách ≥ 50 m | d ≥ 50 | 74,5% (1085/1456) | 74,4% (1083/1456) | −0,1 | Thấp ở cả hai bản, v2 không tệ hơn |
| Class 1 | nhãn cls = 1 (xe con) | 82,8% (3808/4597) | 82,4% (3787/4597) | −0,5 | |
| Class 2 | cls = 2 (xe tải nhỏ, van) | 91,0% (202/222) | 91,0% (202/222) | 0,0 | |
| Class 3 | cls = 3 (xe buýt) | 80,6% (125/155) | 80,6% (125/155) | 0,0 | Recall không đổi nhưng v2 co chiều dài: 30 episode `size` class 3 ở v2, 0 ở v1 |
| Class 4 | cls = 4 (xe hai bánh) | 83,9% (1107/1320) | 82,8% (1093/1320) | −1,1 | v2 thêm 7 episode `yaw` class 4, v1 không có |
| Class 5 | cls = 5 (người đi bộ) | 84,5% (441/522) | 44,3% (231/522) | −40,2 | Lát làm thay đổi kết luận |
| < 8 điểm LiDAR trong hộp | `n_points` < 8 | 8,2% (73/888) | 8,0% (71/888) | −0,2 | Thấp ở cả hai bản |
| 0 điểm LiDAR | `n_points` = 0 | 7,1% (46/649) | 6,9% (45/649) | −0,2 | |
| 8–30 điểm | | 92,8% (1637/1764) | 89,3% (1576/1764) | −3,5 | |
| 30–100 điểm | | 93,2% (1615/1732) | 86,1% (1492/1732) | −7,1 | v2 mất hộp có đủ điểm |
| ≥ 100 điểm | | 97,0% (2358/2432) | 94,5% (2299/2432) | −2,4 | |
| Gần khoảng đứt dữ liệu | seq02–05, frame cách một khoảng đứt (hoặc frame ngay trước nó) ≤ 2 frame | 89,2% (1333/1495) | 85,2% (1274/1495) | −3,9 | Gần khoảng đứt không tệ hơn phần còn lại |
| Xa khoảng đứt | seq02–05, các frame còn lại | 79,8% (2919/3659) | 76,9% (2814/3659) | −2,9 | |

## Các lát nhóm tự chọn

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Δ | Nhận xét |
| --- | --- | --- | --- | --- | --- |
| Class 5, ≥ 30 điểm, ngoài vùng có vấn đề dữ liệu | người đi bộ thấy rõ | 95,9% (213/222) | 25,7% (57/222) | −70,3 | v2 bỏ sót người đi bộ dù có nhiều điểm |
| Class 5, d < 20 m | người đi bộ gần | 91,7% (121/132) | 26,5% (35/132) | −65,2 | |
| Class 5, d ≥ 20 m | | 82,1% (320/390) | 50,3% (196/390) | −31,8 | |
| Mọi class trừ 5 | | 83,3% (5242/6294) | 82,7% (5207/6294) | −0,6 | Bỏ người đi bộ thì gần như không suy giảm |
| Trong cung mất điểm | hộp nhãn nằm trong cung ~120° không có điểm LiDAR (seq01 f40–54, seq03 f38–50, seq04 f10–24, seq05 f38–52) | 14,7% (82/559) | 14,7% (82/559) | 0,0 | Hai bản trượt như nhau |
| seq03 f22–30 | frame nhãn lệch 1 frame so với dữ liệu (xem dưới) | 7,6% (9/118) | 7,6% (9/118) | 0,0 | Hai bản trượt như nhau |
| 9 track nhãn "ma" | hộp 0 điểm, kích thước giữ nguyên tuyệt đối, không bản nào dự đoán | 0,0% (0/45) | 0,0% (0/45) | 0,0 | |
| Phần sạch | bỏ 3 nhóm trên | 91,7% (5592/6095) | 87,7% (5347/6095) | −4,0 | Chênh lệch còn lớn hơn khi bỏ vùng có vấn đề dữ liệu |
| Phần sạch, ≥ 30 điểm | | 95,7% (3935/4110) | 91,3% (3753/4110) | −4,4 | |
| Vị trí đầu sequence | frame 0–19 | 88,0% (2427/2758) | 83,8% (2310/2758) | −4,2 | |
| Vị trí giữa | frame 20–39 | 83,2% (1808/2174) | 79,2% (1722/2174) | −4,0 | |
| Vị trí cuối | frame 40–59 | 76,9% (1448/1884) | 74,6% (1406/1884) | −2,2 | Cuối thấp ở cả hai bản do 3 trong 4 cung mất điểm rơi vào f38–54 |

Mọi lát trên đều có mẫu số ≥ 45, nên không lát nào bị đánh dấu ít mẫu.

## Lát nào suy giảm nhiều nhất từ v1 sang v2?

Class 5 (người đi bộ): 441/522 → 231/522, mất 210 hộp. Đếm theo hộp, v2 mất 245 hộp mà v1 khớp được và không khớp thêm hộp nào v1 bỏ sót. Trong 245 hộp đó có 208 hộp class 5, 21 hộp class 1, 14 hộp class 4 và 2 hộp dưới 8 điểm. Như vậy 85% phần suy giảm recall nằm ở người đi bộ. Lát khoảng cách 10–20 m và lát 30–100 điểm trông giảm mạnh chỉ vì người đi bộ tập trung ở đó; bỏ class 5 ra thì lát 10–20 m chỉ còn −1,1 điểm.

## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

- Cung mất điểm: 82/559 ở cả hai bản. Trong 15 frame liền, một cung khoảng 120° hoàn toàn không có điểm LiDAR (đếm trên ô 10°, ≥ 6 ô liền nhau dưới 5 điểm). Hướng nghi: SNS.
- seq03 f22–30: 9/118 ở cả hai bản. Khoảng cách trung vị từ hộp nhãn tới hộp dự đoán gần nhất cùng frame là 4,6–19,3 m, nhưng so với dự đoán của frame k+1 thì chỉ 0,10–0,23 m ở cả 9 frame. Frame ngay trước (f21) là khoảng đứt 2 s. Hướng nghi: PRC, nhãn bị gán lệch một frame sau khoảng đứt.
- 9 track ma: 0/45 ở cả hai bản. Hướng nghi: LBL (hộp thừa).
- < 8 điểm và ≥ 50 m: 8,2% và 74,5% ở v1, gần như giữ nguyên ở v2. Đây là giới hạn cảm biến, không phải suy giảm.

Tổng hộp cả hai bản cùng trượt là 1133: 477 trong cung mất điểm, 109 ở seq03 f22–30, 44 ở track ma, 210 dưới 8 điểm, còn lại 293 rải ở các class. Những hộp này kéo recall của cả v1 lẫn v2 xuống nhưng không tạo ra chênh lệch v1 → v2.

## Phân tích theo thời gian

- Lỗi đồng thời trên nhiều track gắn với 5 khối frame cụ thể. seq03 f22: 33/35 hộp nhãn trượt ở cả hai bản; seq04 f23: 27/55 hộp trượt ở v1, 31/55 ở v2; seq03 f44: 14/21. Các khối này đều có giải thích bằng dữ liệu (cung mất điểm hoặc lệch frame) và ảnh hưởng hai bản như nhau.
- Hộp v2 mất so với v1, đếm theo khối 10 frame, rải khắp sequence: seq01 15, 8, 28, 3, 15, 12; seq02 10, 23, 10, 4, 9, 0; seq04 22, 0, 12, 2, 0, 3. Không khối nào trùng một khoảng đứt dữ liệu. Phần suy giảm của v2 không có hình dạng của lỗi quy trình.
- Gần khoảng đứt (±2 frame) recall còn cao hơn xa khoảng đứt (89,2% so với 79,8% ở v1). Riêng khoảng đứt seq03 f21 là có hậu quả: 9 frame nhãn lệch phía sau nó.
- seq03 f5 và các khoảng đứt khác làm cả v1 và v2 khởi tạo lại pred ID (ví dụ L1108, L1111, L1112 đổi ID ở f5 ở cả hai bản). Đây là IDSW do xử lý khoảng đứt, có ở cả hai bản nên không giải thích phần IDSW tăng thêm của v2.
