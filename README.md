<h1 align="center">Day 28 · Phân loại lỗi mô hình 3D theo nguyên nhân gốc</h1>

<p align="center">
  <img alt="5 sequence × 60 frame" src="https://img.shields.io/badge/D%E1%BB%AF_li%E1%BB%87u-5_sequence_%C3%97_60_frame-2e548a?style=flat-square">
  <img alt="Mẫu 40 episode" src="https://img.shields.io/badge/M%E1%BA%ABu-40_episode-b54708?style=flat-square">
  <img alt="Tối đa 30 thao tác sửa nhãn" src="https://img.shields.io/badge/S%E1%BB%ADa_nh%C3%A3n-%E2%89%A430_thao_t%C3%A1c-8a2e2e?style=flat-square">
  <img alt="Buổi 180 phút" src="https://img.shields.io/badge/Bu%E1%BB%95i-180_ph%C3%BAt-2f8f5b?style=flat-square">
  <img alt="Rubric 100 điểm" src="https://img.shields.io/badge/Rubric-100_%C4%91i%E1%BB%83m-667085?style=flat-square">
</p>

<h3 align="center">Đội mô hình báo recall v2 giảm so với v1.<br><em>Bao nhiêu là lỗi mô hình, bao nhiêu là lỗi nhãn, cảm biến hay quy trình?</em></h3>

<p align="center"><a href="docs/lab-day28.html"><b>Mở bài lab đầy đủ (HTML)</b></a></p>

---

## Bài này làm gì

Đội mô hình phát hành detector + tracker 3D bản v2 và công bố thẻ báo cáo: recall gộp 5 sequence giảm từ 83,4% (v1) xuống 79,8% (v2), IDSW tăng từ 49 lên 94. Nhóm là đội đánh giá độc lập. Nhóm tái lập số liệu, cắt lát, rồi gán nguyên nhân gốc cho một mẫu 40 episode lỗi:

| Mã | Nguyên nhân gốc | Ví dụ dấu hiệu |
| --- | --- | --- |
| **MDL** | Mô hình | Hộp nhãn có đủ điểm LiDAR, gần xe, nhưng v2 bỏ sót hoặc đổi ID |
| **LBL** | Nhãn | Kích thước nhãn nhảy giữa các frame, hướng lật 180°, class sai, hộp nhãn không có điểm nào |
| **SNS** | Cảm biến | Rất ít điểm LiDAR trong hộp, vật ở xa hoặc bị che |
| **PRC** | Quy trình | Lỗi dồn quanh khoảng đứt dữ liệu, lệch frame giữa nhãn và dữ liệu |

Không có nhãn chuẩn trong gói. Kết luận “chưa đủ chứng cứ” kèm phép đo tiếp theo là hợp lệ.

Sau buổi này, bạn làm được:

- Tái lập một chỉ số đã công bố và giải thích chênh lệch bằng giao thức đo.
- Dùng episode thay cho từng frame lỗi làm đơn vị phân tích.
- Tách lỗi mô hình khỏi lỗi nhãn, cảm biến và quy trình bằng bằng chứng có số.
- Sửa nhãn theo bằng chứng, không sửa cho khớp mô hình.

<p align="center"><img src="docs/images/quy-trinh-triage.svg" alt="Sáu bước của buổi lab, từ thẻ báo cáo đến quyết định, kèm tệp nộp ở mỗi bước" width="760"></p>

Các hình trong repo là sơ đồ tổng hợp. Dữ liệu thật chịu NDA nên không có ảnh chụp. Lab đầy đủ có thêm hình sáu loại episode và hình dạng thường gặp theo nguyên nhân gốc.

## Bắt đầu ở đây

| Bạn muốn làm gì? | Mở gì trước? | Bạn làm ra gì? |
| --- | --- | --- |
| Hiểu bài và lịch buổi | [docs/lab-day28.html](docs/lab-day28.html) | Biết sáu chặng và mốc nộp |
| Phân loại episode, sửa nhãn | [error_triage.html](error_triage.html) | `triage.json`, `fixes.csv` |
| Đo lại chỉ số | `python -m evalkit --help` | `metrics_repro.md`, `slices.md` |
| Theo dõi mốc giờ | [CHECKPOINTS.md](CHECKPOINTS.md) | Tệp trong `ket-qua/` đúng mốc |
| Chia vai trong nhóm | [TEAM.md](TEAM.md) | `ket-qua/team.md` |
| Biết cách chấm | [RUBRIC.md](RUBRIC.md) | — |
| Giữ đúng quy định dữ liệu | [RULES.md](RULES.md) | Không commit dữ liệu |
| Nộp bài | [SUBMISSION.md](SUBMISSION.md) | Tag `fixes-d28`, `nop-d28` |

## Chuẩn bị

1. Một thành viên bấm **Use this template → Create a new repository**, chọn **Private**. Không dùng nút Fork: fork của repo public luôn public, mà hồ sơ trong `ket-qua/` có số liệu từng track. Thêm cả nhóm làm collaborator và mời coach của lớp với quyền Read, rồi mỗi người clone repo nhóm.
2. Cài phụ thuộc (chỉ cần numpy):

   ```sh
   python -m pip install -r requirements.txt
   ```

3. Đầu buổi coach phát tệp nén `student_pack`. Giải nén để `student_pack/` nằm ngay trong thư mục gốc repo, cạnh `error_triage.html` (thư mục này đã nằm trong `.gitignore`). Rồi kiểm:

   ```sh
   python check_setup.py
   ```

4. Mở `error_triage.html` bằng trình duyệt (bấm đúp là đủ, không cần server). Nhập mã nhóm ở góc trên.

## Lịch 180 phút

```mermaid
gantt
  dateFormat mm
  axisFormat %M′
  T1 Nhóm, vai trò            :t1, 00, 10m
  T2 Tái lập số liệu          :t2, after t1, 20m
  T3 Cắt lát, thời gian       :t3, after t2, 15m
  T4 Phân loại 40 episode     :crit, t4, after t3, 45m
  T5 Sửa nhãn (nộp một lần)   :crit, t5, after t4, 20m
  T6 Báo cáo, quyết định      :t6, after t5, 25m
  Trình bày, exit ticket      :t7, after t6, 45m
```

| Phút | Chặng | Nộp trong `ket-qua/` |
| --- | --- | --- |
| 0–10 | T1 Nhóm, vai trò, mã nhóm | `team.md` |
| 10–30 | T2 Tái lập số liệu v1 và v2 | `metrics_repro.md` |
| 30–45 | T3 Cắt lát và phân tích theo thời gian | `slices.md` |
| 45–90 | T4 Phân loại nguyên nhân gốc cho mẫu 40 episode | `triage.json`, `sample40.json` |
| 90–110 | T5 Sửa nhãn có bằng chứng, tối đa 30 thao tác | `fixes.csv` (nộp một lần, tag `fixes-d28`) |
| 110–135 | T6 Báo cáo một trang, quyết định Release / Hold / Rework | `report.md`, `decision.md`, `present.pdf` |
| 135–180 | Trình bày 6′ + chất vấn 3′ mỗi nhóm | exit ticket |

## Công cụ

| Công cụ | Dùng để | Giới hạn |
| --- | --- | --- |
| `python -m evalkit --metrics all [--v1] [--iou 0.5] [--consecutive-idsw]` | Recall, precision, IDSW, Frag gộp hoặc theo sequence | Không giới hạn |
| `python -m evalkit --episodes sequence_0N [--json]` | Liệt kê episode lỗi và bằng chứng của từng episode | Không giới hạn |
| `python -m evalkit --sample MA_NHOM` | Ghi `ket-qua/sample40.json` | Mẫu cố định theo mã nhóm |
| `error_triage.html` | Thẻ báo cáo, bản đồ nhiệt episode, mẫu 40 episode, trình xem BEV, gán nguyên nhân, bảng sửa nhãn | Mẫu 40 episode; 30 thao tác sửa |
| `templates/` | Khuôn cho mọi tệp nộp | Chép sang `ket-qua/` rồi điền |

<p align="center"><img src="docs/images/giao-dien-error-triage.svg" alt="Thẻ 3 của error_triage.html với 8 chú thích đánh số" width="760"></p>

Thẻ 3 của `error_triage.html`: chọn episode ở cột trái, xem BEV và đồ thị số điểm, gán nguyên nhân gốc, ghi bằng chứng có số. Mã episode trong hình là giả.

<p align="center"><img src="docs/images/sau-loai-episode.svg" alt="Sáu loại episode lỗi và quy tắc gộp frame thành episode" width="760"></p>

Ghi chú của `error_triage.html` lưu trong trình duyệt (localStorage) theo mã nhóm. Xuất `triage.json` thường xuyên; xóa dữ liệu trình duyệt là mất ghi chú.

## Giao thức đo của đội mô hình

| Mục | Giá trị |
| --- | --- |
| Khớp | BEV IoU ≥ 0,3, tham lam (cặp IoU cao nhất trước), không xét class |
| Gộp | Cộng tử số và mẫu số của 5 sequence rồi mới chia |
| Dữ liệu | 5 sequence × 60 frame LiDAR, nhãn 3D có track ID, dự đoán v1 và v2 có điểm tin cậy |
| Hệ tọa độ LiDAR | x sang trái, y ngược chiều xe chạy, z lên |

## Bản đồ repo

```
error_triage.html     công cụ phân loại (một tệp, mở bằng trình duyệt)
evalkit/              đọc gói, IoU BEV, khớp, chỉ số, episode, mẫu 40
docs/lab-day28.html   bài lab đầy đủ (mục 1–11)
templates/            khuôn tệp nộp
ket-qua/              tệp nộp của nhóm
tests/                kiểm evalkit (python -m pytest -q tests)
check_setup.py        kiểm máy và gói dữ liệu
student_pack/         gói coach phát (không commit)
```
