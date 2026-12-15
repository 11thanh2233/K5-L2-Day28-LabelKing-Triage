# Báo cáo cá nhân · Day 28

- MSSV: 2A202603322
- Họ và tên: Lê Vĩnh Khải
- Mã nhóm và vai trò: LABELKING, P4 Trưởng báo cáo

## Việc đã thực hiện

T4 mình phân loại 8 episode id và fp. Từ T6 mình viết [báo cáo nhóm](group_report.md), [decision.md](../../ket-qua/decision.md) và dựng [present.pdf](../../ket-qua/present.pdf) gồm 5 slide chính và 1 slide nâng cao. Mình cũng tính recall có trọng số: người đi bộ và xe hai bánh trọng số 2, các class khác 1, dùng chung cho v1 và v2.

## Kiểm chứng và điều đã học

Recall có trọng số mình tính hai lần với hai bộ trọng số khác nhau. Bộ chính cho v1 7231/8658 = 83,52%, v2 6762/8658 = 78,10%, chênh −5,42 điểm. Bộ nặng hơn (class 5 là 3, class 4 là 2, class 3 là 1,5) cho chênh −7,33. Chênh lệch luôn rộng hơn recall thường (−3,60) dù đổi trọng số, nên quyết định Rework không phụ thuộc vào việc mình chọn trọng số nào.

Phần khó nhất với mình là viết giới hạn của phép quy nguyên nhân. 24/40 episode là MDL, nhưng con số đó không có nghĩa 60% phần tụt recall là do mô hình. Episode có độ dài khác nhau, mẫu chỉ có 40 trên 1009, và cách đếm theo hộp (208/245 hộp mất là người đi bộ) mới là phép đo trực tiếp hơn. Trong báo cáo mình tách hai phép đo này ra và không cộng chúng với nhau.

Điều kiện nhận lại v2 mình đặt bằng số của chính v1 (class 5 ≥ 441/522, IDSW ≤ 49). Bên mô hình có mốc rõ để đạt, không phải tranh luận "tốt hơn là bao nhiêu".
