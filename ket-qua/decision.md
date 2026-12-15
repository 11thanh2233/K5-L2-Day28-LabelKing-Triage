# Quyết định — Nhóm LabelKing

Release = đủ tốt để dùng tiếp; Hold = chưa đủ bằng chứng, nêu phép đo cần làm; Rework = lỗi đã xác nhận, nêu phần phải làm lại và ai làm.

| Đối tượng (bản mô hình / sequence) | Quyết định | Lý do (kèm số liệu) | Điều kiện / việc cần làm |
| --- | --- | --- | --- |
| Mô hình v2 | Rework | Recall 79,78% (5438/6816) so với v1 83,38% (5683/6816). v2 mất 245 hộp v1 khớp được và không khớp thêm hộp nào; 208/245 là người đi bộ (class 5: 441/522 → 231/522). IDSW 49 → 94. 30 episode size class 3 và 52 FP 0 điểm chỉ có ở v2 | Đội mô hình sửa phần phát hiện class 5, bộ liên kết track và hồi quy kích thước class 3. Điều kiện phát hành: recall class 5 ≥ 84,5%, IDSW ≤ 49, không còn episode size class 3 có tỉ lệ dài < 0,8, đo bằng evalkit trên cùng 5 sequence sau khi áp `fixes.csv` |
| Mô hình v1 | Release (giữ làm bản đang dùng) | Không có suy giảm nào trong các lát đã đo; các vùng recall thấp của v1 (cung mất điểm 82/559, < 8 điểm 73/888) là giới hạn dữ liệu, v2 cũng không tốt hơn | Giữ v1 cho tới khi v2 đạt điều kiện ở dòng trên |
| Bộ nhãn sequence_01 | Rework | 3 track ma (15 hộp, 0 điểm, kích thước giữ nguyên), 2 track sai class, 2 track phóng kích thước, 1 cặp đổi ID ở f38, thiếu nhãn f18–23 trước L1273, 2 cặp nhãn trùng một vật | Đã sửa 11 thao tác trong `fixes.csv`. Còn lại: thêm hộp cho f18–23, gộp hoặc xóa cặp nhãn trùng sau khi xem đám mây gốc. Người làm: nhóm gán nhãn, QC bởi trưởng sửa nhãn |
| Bộ nhãn sequence_03 | Rework (quy trình) | f22–30 nhãn lệch đúng 1 frame sau khoảng đứt 2 s ở f21: khoảng cách trung vị tới dự đoán gần nhất 4,6–19,3 m cùng frame, 0,10–0,23 m so với frame k+1; recall 9/118 ở cả hai bản | Gán lại 9 frame theo timestamp; thêm bước kiểm khớp timestamp nhãn–dữ liệu sau mỗi khoảng đứt. Không sửa bằng `fixes.csv` vì không có thao tác dời frame |
| Bộ nhãn sequence_04 | Rework | 3 track ma, 2 track phóng kích thước, L1330 chứa hai vật (nhảy ngang 14 m ở f28) | Đã sửa 6 thao tác. Kiểm lại L1378 lật hướng 4 frame |
| Bộ nhãn sequence_05 | Rework | 3 track ma, 1 track sai class, 2 track phóng kích thước, L1424 lật hướng 5 frame, L1426 lật 3 frame, cặp L1423/L1427 đổi ID ở f33 (tâm nhảy ngang 3,8–4,1 m) | Đã sửa 13 thao tác. Còn: L1426 f34 và cặp L1423/L1427 (4 thao tác) ở vòng sửa sau |
| Bộ nhãn sequence_02 | Release | Không tìm thấy track ma, sai class hay phóng kích thước; 0 hộp trong cung mất điểm hay đoạn lệch frame | Không cần làm thêm |
| Dữ liệu cảm biến seq01, 03, 04, 05 | Hold | 4 khối 13–15 frame mất trọn cung ~120° (559 hộp nhãn, recall 14,7% ở cả hai bản). Chưa biết do cảm biến, do bước nén hay do cắt dữ liệu | Đội dữ liệu kiểm log thô của LiDAR ở 4 khối này. Trong lúc chờ, báo chỉ số có và không có các frame này |
