# Nộp bài · Day 28

Cả nhóm dùng chung một repo **private** tạo bằng Use this template (không fork; xem README). Coach của lớp phải có quyền Read. Hồ sơ nằm trong `ket-qua/`; khuôn ở `templates/`.

Phút 110, sau khi commit `ket-qua/fixes.csv`:

```sh
git tag fixes-d28
git push origin fixes-d28
```

Coach chấm `fixes.csv` đúng một lần tại commit mà `fixes-d28` trỏ tới; sửa sau tag không được tính. Phút 135, sau khi commit các tệp còn lại:

```sh
git tag nop-d28
git push origin nop-d28
```

Mỗi thành viên nộp link repo nhóm lên LMS. Exit ticket nộp cá nhân theo phiếu của coach (khuôn: `templates/exit_ticket.md`).

| Chặng | Tệp trong `ket-qua/` | Người giữ |
| --- | --- | --- |
| T1 | `team.md` | Điều phối |
| T2 | `metrics_repro.md` | Trưởng đánh giá |
| T3 | `slices.md` | Trưởng đánh giá |
| T4 | `triage.json`, `sample40.json` | Trưởng phân loại |
| T5 | `fixes.csv` | Trưởng sửa nhãn |
| T6 | `report.md`, `decision.md`, `present.pdf` | Trưởng báo cáo |
| Nâng cao | `cvat_features.md` + mã trong `ket-qua/tinh-nang/` (tùy chọn) | bất kỳ |

Không commit `student_pack/`, ảnh chụp màn hình hay tệp xuất khác ngoài các tệp trên; `.gitignore` đã bỏ qua các loại tệp này. Chạy `git status` trước mỗi lần push.
