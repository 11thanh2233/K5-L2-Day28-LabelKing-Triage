# Exit ticket — Võ Duy Thành, nhóm LabelKing

1. So recall của v1 và v2 trên đúng tập hộp đó. Nếu cả hai bản cùng trượt (cung mất điểm: 82/559 ở cả v1 và v2) thì đổi mô hình không cứu được, lỗi nằm ở dữ liệu hoặc nhãn. Nếu v1 khớp mà v2 trượt (class 5 ≥ 30 điểm: 213/222 so với 57/222) thì là mô hình. Một bản làm mốc đối chứng cho bản kia.

2. Một object bị trượt 12 frame liên tiếp là một sự kiện, không phải 12 lỗi độc lập. seq03 L1336 trượt 12 frame vì nằm trong cung mất điểm f39–50: đếm theo frame thì một xe đỗ này nặng bằng 12 episode miss lẻ tẻ, và SNS trông lớn hơn thực tế.

3. Chưa chắc: các cờ YAW lật một frame của công cụ (49 cờ ngoài danh sách) là thói quen của dữ liệu gốc chứ không phải lỗi nhãn. Cách làm chắc hơn: lấy ngẫu nhiên 10 cờ, xem hình dạng đám điểm ở frame trước và sau để biết đầu xe nằm ở đâu.
