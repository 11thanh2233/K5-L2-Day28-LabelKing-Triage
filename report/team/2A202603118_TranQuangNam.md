# Báo cáo cá nhân · Day 28

- MSSV: 2A202603118
- Họ và tên: Trần Quang Nam
- Mã nhóm và vai trò: LABELKING, P5 Điều phối, trưởng nhóm

## Việc đã thực hiện

T1 mình lập [TEAM.md](../../TEAM.md), chia vai và chia 40 episode của mẫu thành 5 phần 8 episode, mỗi người phản biện chéo thêm 5 episode của người khác. Trong buổi mình giữ giờ theo mốc phút 90, 110, 135, giữ quy tắc dữ liệu (không ảnh BEV, không file nhãn, chỉ số tổng hợp) và là người tạo tag `fixes-d28`, `nop-d28`.

Phần nâng cao A mình viết [cvat_features.md](../../ket-qua/cvat_features.md): 6 tính năng, mỗi cái lấy từ một chỗ cả nhóm bị vướng hôm nay. Ví dụ 9 track ma, 4 cung mất điểm với 559 hộp nhãn, seq03 f22–30 lệch frame.

## Kiểm chứng và điều đã học

Trước mỗi commit mình chạy `git status --short` rồi `git diff --cached --name-only`, đối chiếu với bảng trong `SUBMISSION.md`. `.gitignore` của repo đã chặn `*.csv` và `*.json`; `fixes.csv`, `triage.json`, `sample40.json` vào được là nhờ các dòng ngoại lệ riêng trong `ket-qua/`. Một lần `git add` cả thư mục là đủ để kéo theo file tạm.

Với danh sách tính năng, mình kiểm từng con số trong bảng bằng cách tìm lại nó trong `metrics_repro.md`, `slices.md` hoặc `triage.json`. Có hai câu mình bỏ ra vì không có số đo đi kèm. Điều rút ra là cột "đo trước / sau" khó viết hơn cột "hành vi mong muốn" nhiều. Tính năng nào mình không nghĩ ra cách đo thì chưa chắc nó giải quyết đúng vấn đề, như tính năng phát hiện lệch frame ở seq03: viết được hành vi nhưng nhóm chưa có số "sau".
