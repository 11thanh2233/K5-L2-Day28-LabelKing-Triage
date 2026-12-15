# Báo cáo cá nhân · Day 28

- MSSV: 2A202603169
- Họ và tên: Nguyễn Minh Hiếu
- Mã nhóm và vai trò: LABELKING, P2 Trưởng phân loại

## Việc đã thực hiện

Em tạo mẫu bằng `python -m evalkit --sample LABELKING` (40 trên 1009 episode của v2: 15 id, 12 miss, 6 size, 4 fp, 2 yaw, 1 cls) và lưu vào [sample40.json](../../ket-qua/sample40.json). Phần của em ở T4 là 8 episode id; sau đó em gom phần của 4 bạn, xử lý chỗ trùng và kiểm thứ tự trong [triage.json](../../ket-qua/triage.json). Thứ tự phải giống hệt mẫu, và mục nào cũng phải có ít nhất một con số trong bằng chứng.

Kết quả cuối: 24 MDL, 12 SNS, 3 LBL, 1 PRC.

## Kiểm chứng và điều đã học

Em kiểm bằng một đoạn script nhỏ: so danh sách `ep` trong `triage.json` với `sample40.json` theo đúng thứ tự, và kiểm mỗi `evidence` có chữ số. Cả 40 mục qua.

Chỗ em phải suy nghĩ lâu nhất là ranh giới SNS và MDL. Episode `04-miss-L1192-10` nhìn qua giống mô hình bỏ sót. Nhưng hộp có 1193 điểm ở f9 rồi rơi về 0 ở f10–12, đúng lúc seq04 mất trọn cung 0°–120°, và v1 cũng trượt 3/3 frame (cả nhóm đo được 82/559 hộp khớp trong các cung như vậy). Gán MDL thì sai, vì đổi mô hình cũng không lấy lại được. Ngược lại, episode id của v2 em không gán theo loại lỗi: mỗi cái em xem v1 có giữ được ID ở cùng đoạn không, rồi mới quyết.

Điều em học được: số SNS khá cao (12/40), nên nếu nhóm chỉ đếm "episode miss" rồi đổ hết cho v2 thì kết luận sẽ bị phóng đại. Tuy vậy em vẫn chưa chắc với vài mục SNS ở rìa cung, khi hộp chỉ nằm một phần trong vùng mất điểm.
