# Quy định làm bài · Day 28

- **Dữ liệu VinFast (theo thỏa thuận bảo mật):** không chụp, không chia sẻ, không nộp file/ảnh/nhãn VinFast; báo cáo chỉ ghi số tổng hợp.
- `student_pack/` nằm trong `.gitignore`; không commit, không gửi qua chat, không chép sang máy ngoài nhóm. Hết buổi thì xóa bản giải nén nếu coach yêu cầu.
- Không đưa ảnh chụp màn hình trình xem BEV hay bản đồ nhiệt vào slide, báo cáo hay kênh chat. Cần minh họa thì mở `error_triage.html` trực tiếp khi trình bày.
- Công cụ AI chỉ dùng khi coach cho phép, và chỉ trên số liệu tổng hợp. Không tải gói, ảnh hay số liệu từng hộp lên công cụ AI bên ngoài. Nếu dùng, ghi cách nhóm kiểm lại gợi ý.
- Repo này public nên **không fork** (fork của repo public luôn public). Repo của nhóm tạo bằng **Use this template**, chọn **Private**, và giữ private đến hết khóa.
- Không có nhãn chuẩn. Không xin đáp án; không suy ra nhãn sạch từ nguồn khác. Gói nào có tệp hay thư mục mang tên `coach`, `truth` hay `gold` thì dừng lại và báo coach.
- Mẫu 40 episode cố định theo mã nhóm. Chọn mã ở phút 10 và giữ nguyên; `sample40.json` phải trùng với mẫu `error_triage.html` hiện.
- Mỗi `evidence` trong `triage.json` có ít nhất một con số. Khi hai giả thuyết cùng khớp, nêu cả hai và phép đo phân biệt chúng.
- Sửa nhãn tối đa 30 thao tác, dựa trên điểm LiDAR, không dựa trên việc làm nhãn khớp dự đoán v2. `fixes.csv` nộp **một lần** ở phút 110; coach chấm một lần và chỉ trả điểm tổng hợp.
- Giữ đúng tên tệp nộp. Dùng bí danh hoặc mã vai trong hồ sơ.
