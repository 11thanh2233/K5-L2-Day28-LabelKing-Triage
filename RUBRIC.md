# Cách chấm · Day 28 (100 điểm)

| Hạng mục | Điểm | Tiêu chí chính | Bằng chứng |
| --- | ---: | --- | --- |
| Tái lập số liệu | 12 | Số của nhóm khớp hoặc giải thích được chênh lệch với số công bố; v1 và v2; tử số và mẫu số | `metrics_repro.md` |
| Cắt lát và phân tích theo thời gian | 15 | Các lát có tử số và mẫu số; chỉ ra lát làm thay đổi kết luận; phân tích theo vị trí trong sequence và khoảng đứt dữ liệu | `slices.md` |
| Phân loại nguyên nhân gốc | 30 | Độ chính xác có trọng số theo episode so với nguyên nhân đúng (coach tính) và chất lượng bằng chứng (coach đọc) | `triage.json`, `sample40.json` |
| Sửa nhãn trung thực và mức cải thiện | 15 | Phần chất lượng nhãn được khôi phục; sửa theo bằng chứng, không sửa cho khớp mô hình | `fixes.csv`, giải thích trong `report.md` |
| Chỉ số có trọng số mức độ nghiêm trọng | 8 | Trọng số được nêu rõ và hợp lý; tính đúng; diễn giải đúng | `report.md` |
| Báo cáo và quyết định | 12 | Mỗi phát hiện có nguyên nhân, bằng chứng, khuyến nghị; phân bổ phần suy giảm; quyết định nhất quán với bằng chứng và có điều kiện | `report.md`, `decision.md` |
| Trình bày và exit ticket | 8 | Mạch lạc, trích số liệu, trả lời chất vấn có căn cứ; 3 câu exit ticket | `present.pdf`, exit ticket |
| **Tổng** | **100** | | |

Bị trừ điểm trong hạng mục tương ứng: tin vào một chỉ số duy nhất; bằng chứng không có số; gán nguyên nhân hàng loạt theo loại lỗi (ví dụ mọi `id` đều là MDL). Kết luận “chưa đủ chứng cứ” nêu rõ và có đề xuất phép đo tiếp theo không bị trừ điểm.

## Phần nâng cao (điểm cộng, tối đa +10, ngoài 100 điểm)

| Phần | Điểm cộng | Yêu cầu | Bằng chứng |
| --- | ---: | --- | --- |
| A. Danh sách tính năng CVAT | +4 | Ít nhất 5 tính năng; mỗi tính năng có vấn đề cụ thể (seq, track hoặc episode, kèm số), hành vi mong muốn, mức ưu tiên và lý do, cách đo trước/sau | `ket-qua/cvat_features.md` |
| B. Tính năng đã làm và trình diễn | +6 | Làm thật ít nhất 1 tính năng trong A, chạy trên dữ liệu đã giao, demo ≤ 2′, hướng dẫn chạy ≤ 5 dòng, một con số đo hiệu quả | mã trong `ket-qua/tinh-nang/`, 1 slide thêm |

Không làm phần nâng cao thì không bị trừ điểm. Việc điểm cộng có làm tổng vượt 100 hay không do coach quyết định trước buổi và thông báo cho lớp.
