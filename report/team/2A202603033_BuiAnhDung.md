# Báo cáo cá nhân · Day 28

- MSSV: 2A202603033
- Họ và tên: Bùi Anh Dũng
- Mã nhóm và vai trò: LABELKING, P3 Trưởng sửa nhãn

## Việc đã thực hiện

- T4: phân loại 8 episode miss.
- T5: viết [fixes.csv](../../ket-qua/fixes.csv), đủ 30 dòng:
  - 9 `delete_label` cho track ma;
  - 3 `set_class` về class 1 (seq01 L1116, L1196, seq05 L1199);
  - 6 `set_size` cho xe con bị phóng to;
  - 3 `split` và 2 `merge` cho L1330 và cặp L1324/L1329;
  - 7 `set_yaw` cho seq05 L1424 và L1426.

## Kiểm chứng và điều đã học

Mỗi dòng tôi dựa vào điểm LiDAR, không dựa vào dự đoán. Track ma: 0 điểm ở cả 5 frame, l/w/h không đổi đến hai số lẻ. Kích thước: cả ba chiều cùng lớn hơn trung vị class 1 khoảng 1,3 lần. Tôi chia cho hệ số trung bình nhân để ra kích thước mới, và với track có từ 60 điểm trở lên thì so thêm với bề rộng đám điểm. Với split, tôi tính ID mới theo quy tắc 30000 + số thứ tự dòng (30019, 30020, 30021) trước khi viết hai dòng merge. Viết sai một số là cặp merge đổi ID hỏng luôn.

Sau đó tôi áp 30 dòng vào một bản sao nhãn và chạy lại evalkit. Episode v1 giảm từ 806 xuống 782 (size về 0, IDSW 49 xuống 46). Recall chỉ nhích từ 83,4% lên 83,9%, chủ yếu vì mẫu số giảm 45 hộp ma. Bài học của tôi: sửa nhãn làm phép so sánh sạch hơn, nhưng không đổi kết luận về v2. Khoảng cách v1 và v2 vẫn khoảng 3,6 điểm.

Còn một lỗi tôi bỏ sót. L1426 bị lật hướng cả ở f34, không chỉ f32–33. Công cụ của Thành chạy trên bản đã sửa vẫn báo cờ ở f34, xem lại hướng của f33 và f34 thì đúng là sót. Hết 30 dòng nên tôi để lại cho lượt sửa sau.
