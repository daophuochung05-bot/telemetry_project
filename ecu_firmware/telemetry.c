#include "telemetry.h"
#include <stdio.h>
#include <stdlib.h>

// Hàm tạo dữ liệu giả lập ngẫu nhiên hoặc tăng dần theo thời gian
void generate_mock_data(TelemetryPacket_t *packet) {
  packet->vehicle_id = 0xAA;                // ID cố định của xe
  packet->speed = 80 + (rand() % 40);       // Vận tốc dao động 80 - 120 km/h
  packet->engine_temp = 90 + (rand() % 15); // Nhiệt độ 90 - 105 độ C

  // Giả lập trạng thái bit-field
  packet->status.airbag_deployed = 0;
  packet->status.brake_status = rand() % 2;
  packet->status.engine_warning = 0;
  packet->status.seatbelt_fastened = 1;
}

// Hàm chuyển đổi Struct thô sang chuỗi Hex (Ví dụ: "AA0050005F0A")
void serialize_packet(const TelemetryPacket_t *packet, char *output_hex) {
  uint8_t *raw_ptr = (uint8_t *)packet;
  for (size_t i = 0; i < sizeof(TelemetryPacket_t); i++) {
    // In từng byte dưới dạng Hex 2 ký tự (in hoa) vào chuỗi
    sprintf(output_hex + (i * 2), "%02X", raw_ptr[i]);
  }
}