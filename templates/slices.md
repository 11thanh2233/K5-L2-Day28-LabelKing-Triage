# Cắt lát — Nhóm <tên>

Mỗi ô recall ghi cả tỉ lệ và tử số / mẫu số, ví dụ `71,2% (412/579)`. Lát có mẫu số dưới 30 thì ghi rõ là ít mẫu.

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Nhận xét |
| --- | --- | --- | --- | --- |
| Khoảng cách 0–10 m | khoảng cách BEV từ tâm hộp nhãn tới xe ego | | | |
| Class 5 | | | | |
| < 8 điểm LiDAR trong hộp | theo cột `npts` của `support.csv` | | | |
| Gần khoảng đứt dữ liệu | trong vòng … frame quanh một khoảng đứt | | | |
| (lát nhóm tự chọn) | | | | |

## Lát nào suy giảm nhiều nhất từ v1 sang v2?

…

## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

…
