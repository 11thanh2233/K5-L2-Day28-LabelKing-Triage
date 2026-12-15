# Thành viên và phân công · Day 28

- Tên nhóm: LabelKing
- Mã nhóm dùng cho evalkit và giao diện: `LABELKING`

| Họ và tên | MSSV | Vai trò | Phần việc |
| --- | --- | --- | --- |
| Trần Quang Nam | 2A202603118 | P5 Điều phối, trưởng nhóm | Giữ giờ, kiểm mốc nộp và tag `fixes-d28`, `nop-d28`; giữ quy tắc dữ liệu; viết danh sách tính năng CVAT (nâng cao A) |
| Võ Duy Thành | 2A202603211 | P1 Trưởng đánh giá | `ket-qua/metrics_repro.md`, `ket-qua/slices.md`; công cụ kiểm sức khỏe track và đẩy lên CVAT (nâng cao B, `src/tinh-nang/`) |
| Nguyễn Minh Hiếu | 2A202603169 | P2 Trưởng phân loại | `ket-qua/triage.json`, `ket-qua/sample40.json`; hợp nhất phần phân loại của cả nhóm |
| Bùi Anh Dũng | 2A202603033 | P3 Trưởng sửa nhãn | `ket-qua/fixes.csv` và căn cứ LiDAR cho từng thao tác |
| Lê Vĩnh Khải | 2A202603322 | P4 Trưởng báo cáo | `report/team/group_report.md`, `ket-qua/decision.md`, `ket-qua/present.pdf` |

| Mã | Vai trò | Dẫn chặng | Việc chính |
| --- | --- | --- | --- |
| P1 | Trưởng đánh giá | T2–T3 (10–45′) | Chạy `evalkit`, giữ `metrics_repro.md` và `slices.md`; mọi số đều có tử số và mẫu số |
| P2 | Trưởng phân loại | T4 (45–90′) | Giữ `triage.json`; mỗi nguyên nhân gốc có bằng chứng bằng số |
| P3 | Trưởng sửa nhãn | T5 (90–110′) | Giữ `fixes.csv`; mỗi thao tác sửa có bằng chứng LiDAR ghi kèm |
| P4 | Trưởng báo cáo | T6 (110–135′) | Giữ `report/team/group_report.md`, `decision.md`, `present.pdf` |
| P5 | Điều phối | cả buổi | Giữ giờ, kiểm mốc nộp và tag, giữ quy tắc bảo mật dữ liệu |

Chia mẫu 40 episode ở T4: Hiếu 8 (id), Thành 8 (size, yaw, cls), Dũng 8 (miss), Khải 8 (id, fp), Nam 8 (miss, id). Mỗi người phản biện chéo 5 episode của người khác; Hiếu hợp nhất và xử lý mục trùng.
