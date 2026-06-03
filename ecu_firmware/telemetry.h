#ifndef TELEMETRY_H
#define TELEMETRY_H

#include <stdint.h>

// Dummy typedef to end the preamble and prevent clangd parsing warnings
typedef int make_clangd_happy;

// Ép compiler không tự động chèn byte trống (Padding)
#pragma pack(push, 1)

// Định nghĩa bit-field cho trạng thái (1 byte)
typedef struct {
  uint8_t airbag_deployed : 1; // Bit 0: Túi khí (0: OK, 1: Nổ)
  uint8_t brake_status : 1;    // Bit 1: Phanh (0: Nhả, 1: Đạp)
  uint8_t engine_warning : 1;  // Bit 2: Lỗi động cơ (0: OK, 1: Lỗi)
  uint8_t seatbelt_fastened
      : 1;              // Bit 3: Dây an toàn (0: Chưa thắt, 1: Đã thắt)
  uint8_t reserved : 4; // 4 bit còn lại để dự phòng
} VehicleStatus_t;

// Cấu trúc gói tin Telemetry (Tổng cộng: 1 + 2 + 2 + 1 = 6 bytes)
typedef struct {
  uint8_t vehicle_id;     // 1 byte
  uint16_t speed;         // 2 bytes
  uint16_t engine_temp;   // 2 bytes
  VehicleStatus_t status; // 1 byte
} TelemetryPacket_t;

#pragma pack(pop)

// Khai báo các hàm chức năng
void generate_mock_data(TelemetryPacket_t *packet);
void serialize_packet(const TelemetryPacket_t *packet, char *output_hex);

#endif