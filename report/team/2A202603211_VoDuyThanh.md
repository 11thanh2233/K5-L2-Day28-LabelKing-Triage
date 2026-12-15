# Báo cáo cá nhân · Day 28

- MSSV: 2A202603211
- Họ và tên: Võ Duy Thành
- Mã nhóm và vai trò: LABELKING, P1 Trưởng đánh giá

## Việc đã thực hiện

- T2: chạy `evalkit` cho v1 và v2 trên 5 sequence, ghi bảng tổng, bảng theo sequence và bảng độ nhạy IoU 0,1 / 0,3 / 0,5 vào [metrics_repro.md](../../ket-qua/metrics_repro.md).
- T3: cắt lát bắt buộc (khoảng cách, class, số điểm, khoảng đứt) và lát tự chọn (class 5 có đủ điểm, cung mất điểm, seq03 f22–30, 9 track ma, vị trí frame) trong [slices.md](../../ket-qua/slices.md).
- T4: phân loại 8 episode size, yaw, cls và phản biện 5 episode của bạn khác.
- Nâng cao B: viết [track_health.py](../../src/tinh-nang/track_health.py). Công cụ có 6 phép kiểm trên nhãn (GHOST, CLASS, SIZE, YAW, JUMP, SWAP) và tùy chọn đẩy kết quả thành task 3D trên CVAT.

## Kiểm chứng và điều đã học

Số tái lập khớp `model_report.json` đến từng tử số: v1 recall 5683/6816, v2 5438/6816, IDSW 49 và 94. Tôi so cả bảng theo sequence, không chỉ dòng tổng.

Phần tôi thấy đáng nhớ nhất là đếm theo hộp. v2 mất 245 hộp mà v1 khớp được và không khớp thêm hộp nào v1 bỏ sót; 208/245 hộp đó là người đi bộ. Nhìn bảng khoảng cách thì lát 10–20 m tụt 8,4 điểm, rất dễ kết luận "v2 kém ở tầm trung". Bỏ class 5 ra thì lát đó chỉ còn tụt 1,1 điểm. Lát nào trông xấu cũng phải hỏi lại xem ai đang nằm trong mẫu số.

Với công cụ, tôi đo nó trên danh sách 28 track lỗi cả nhóm đã kiểm tay: bắt 27, sót L1196 (kích thước nằm gần ranh giới class 1 và class 2). Có 90 cờ tổng, riêng YAW có 54 cờ mà chỉ 5 cờ trùng danh sách. Trước khi đo tôi tưởng phép kiểm lật hướng là phần chắc nhất, đo xong thì nó lại là phần nhiều báo động giả nhất. Chạy lại trên bản đã áp `fixes.csv`, công cụ còn cờ ở seq05 L1426 f34, tức là bản sửa của nhóm bỏ sót một frame.
