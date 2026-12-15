# track_health.py

Kiểm sức khỏe track nhãn trước khi đóng job CVAT. Chỉ đọc nhãn, số điểm LiDAR và ego pose, không đọc dự đoán mô hình. Cần Python 3 và numpy.

```sh
python src/tinh-nang/track_health.py --pack data                       # bảng cờ cho 5 sequence, khoảng 1,5 s
python src/tinh-nang/track_health.py --pack data --json ket-qua/health.json
CVAT_USER=... CVAT_PASS=... python src/tinh-nang/track_health.py --pack data --seq sequence_05 --cvat http://localhost:8080
```

Lệnh thứ ba tạo task 3D `D28-LABELKING-health-<seq>` trên CVAT: đám mây BEV (z = 0), mỗi track nhãn thành một track cuboid, thuộc tính `health` theo frame mang tên cờ. Trong CVAT dùng bộ lọc annotation theo thuộc tính `health` khác `ok` để nhảy tới các frame bị cờ.
