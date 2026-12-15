# Exit ticket — Nguyễn Minh Hiếu, nhóm LabelKing

1. Xem số điểm trong hộp theo thời gian. L1192 seq04 có 1193 điểm ở f9 rồi 0 điểm ở f10, cùng lúc cả một cung 120° mất điểm. Một xe không thể mất hết điểm trong 1 s vì đi xa, nên miss ở đây do cảm biến, không phải do mô hình hay nhãn.

2. Episode gom các frame lỗi liên tiếp của cùng track thành một mục cần một kết luận. Ở seq01, L1378 trượt 6 frame f43–49 trong cung mất điểm: tính theo frame thì nó bằng 6 lần một lỗi xe đơn lẻ, còn tính theo episode thì chỉ một, đúng với việc chỉ có một nguyên nhân.

3. Chưa chắc với episode `01-miss-L1434-53`, gán SNS vì bị che (7 điểm). Còn khả năng nhãn nhảy 4,3 m ở f56. Phép đo: so số điểm trong hộp với một hộp dịch ngang 1–2 m quanh đó, xem có cụm điểm của xe khác không.
