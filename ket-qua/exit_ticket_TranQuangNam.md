# Exit ticket — Trần Quang Nam, nhóm LabelKing

1. Đếm số điểm LiDAR trong hộp nhãn. Track ma của nhóm có 0 điểm ở mọi frame và kích thước không đổi, nên mô hình không thể thấy gì để khớp; đó là lỗi nhãn. Hộp có hàng trăm điểm mà v2 vẫn trượt thì là lỗi mô hình.

2. Vì lỗi của một track kéo dài nhiều frame có chung một nguyên nhân. Ví dụ 9 track ma là 45 hộp: đếm theo frame thấy 45 lỗi, đếm theo episode chỉ 9, và cách sửa cũng chỉ 9 dòng `delete_label`.

3. Chưa chắc seq03 f22–30 là do quy trình gán nhãn (lệch frame sau khoảng đứt) chứ không do đồng bộ thời gian cảm biến. Phép đo: dịch nhãn đoạn đó lùi một frame rồi chạy lại evalkit; recall lên gần mức của phần còn lại (hiện 9/118) thì kết luận chắc hơn.
