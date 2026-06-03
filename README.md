# Telemetry Project - ECU & Diagnostic System

Dự án mô phỏng và chẩn đoán dữ liệu Telemetry của Hộp điều khiển động cơ (ECU) trên xe ô tô. Dự án bao gồm hai thành phần chính:
1. **ECU Firmware Simulator (C/C++)**: Mô phỏng dữ liệu hành trình của xe (tốc độ, nhiệt độ động cơ, trạng thái túi khí, phanh, dây an toàn) và mã hóa dưới dạng chuỗi Hex gửi qua cổng Output tiêu chuẩn.
2. **Diagnostic Tool (Python)**: Nhận luồng chuỗi Hex trực tiếp từ ECU, giải mã gói tin theo cấu trúc byte-level và ghi chép thông tin thời gian thực ra tệp CSV để phân tích.

---

## 📂 Cấu trúc thư mục

```text
telemetry_project/
├── data/
│   └── telemetry_log.csv       # Tệp lưu trữ dữ liệu chẩn đoán dạng bảng
├── diagnostic_tool/
│   ├── main.py                 # Điểm khởi chạy bộ nhận và giải mã từ Standard Input
│   └── parser.py               # Thư viện phân tách bit-field và cấu trúc gói tin
├── ecu_firmware/
│   ├── telemetry.h             # Định nghĩa struct gói tin (Packed) và Bit-fields
│   ├── telemetry.c             # Hàm giả lập dữ liệu và serialize sang Hex
│   ├── main.c                  # Luồng gửi dữ liệu liên tục sau mỗi giây
│   └── ecu_program             # File chạy binary sau khi biên dịch
└── README.md                   # Tài liệu hướng dẫn sử dụng (tệp này)
```

---

## ⚙️ Cấu trúc gói tin Telemetry (Protocol Specification)

Gói tin được nén chặt không có byte trống chèn thêm (Sử dụng `#pragma pack(push, 1)`) với tổng kích thước **6 Bytes**:

| Offset (Byte) | Tên trường | Kiểu dữ liệu | Mô tả |
| :--- | :--- | :--- | :--- |
| `0` | `vehicle_id` | `uint8_t` | Định danh xe (Mặc định: `0xAA`) |
| `1 - 2` | `speed` | `uint16_t` | Vận tốc xe (km/h) - Little Endian |
| `3 - 4` | `engine_temp` | `uint16_t` | Nhiệt độ động cơ (°C) - Little Endian |
| `5` | `status` | `uint8_t` | Bit-field trạng thái xe (1 Byte) |

### Chi tiết Bit-field của trường Status:
* **Bit 0**: `airbag_deployed` (Túi khí: `0` - OK, `1` - Đã nổ)
* **Bit 1**: `brake_status` (Phanh: `0` - Nhả phanh, `1` - Đang đạp)
* **Bit 2**: `engine_warning` (Cảnh báo động cơ: `0` - OK, `1` - Lỗi động cơ)
* **Bit 3**: `seatbelt_fastened` (Dây an toàn: `0` - Chưa thắt, `1` - Đã thắt)
* **Bit 4 - 7**: Dự phòng (Reserved)

---

## 🚀 Hướng dẫn cài đặt và vận hành

### 1. Biên dịch ECU Firmware
Di chuyển vào thư mục `ecu_firmware` và tiến hành biên dịch chương trình giả lập:

```bash
cd ecu_firmware
gcc -o ecu_program main.c telemetry.c
```

### 2. Chạy độc lập chương trình giả lập ECU
Bạn có thể chạy thử chương trình để xem luồng dữ liệu Hex sạch được đẩy ra `stdout`:

```bash
./ecu_program
```
*Đầu ra mẫu:*
```text
AA640061000A
AA6500600008
```

### 3. Khởi chạy hệ thống tích hợp (ECU + Diagnostic Tool)
Để truyền dữ liệu trực tiếp từ chương trình C sang script Python xử lý qua cơ chế Đường ống dẫn (Pipe) của hệ điều hành, hãy chạy lệnh sau tại thư mục gốc của dự án:

```bash
./ecu_firmware/ecu_program | python3 diagnostic_tool/main.py
```

Khi chạy tích hợp, màn hình sẽ hiển thị trực quan thông tin được giải mã:
```text
--- DIAGNOSTIC TOOL RUNNING ---
Nhập chuỗi Hex từ ECU (hoặc chạy pipe từ file C). Nhấn Ctrl+C để dừng.

[DATA] Xe: 0xaa | Vận tốc: 100 km/h | Nhiệt độ: 97°C
       Trạng thái -> Phanh: 1, Túi khí: 0

[DATA] Xe: 0xaa | Vận tốc: 101 km/h | Nhiệt độ: 96°C
       Trạng thái -> Phanh: 0, Túi khí: 0
```

### 4. Kiểm tra kết quả lưu trữ
Mỗi khi nhận và giải mã thành công một gói tin, Diagnostic Tool sẽ tự động ghi dữ liệu vào tệp `data/telemetry_log.csv`. 

Để theo dõi dữ liệu mới cập nhật liên tục vào file CSV:
```bash
tail -f data/telemetry_log.csv
```
