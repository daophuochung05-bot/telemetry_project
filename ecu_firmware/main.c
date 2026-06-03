#include "telemetry.h"
#include <stdio.h> 
#include <unistd.h> // Thư viện bắt buộc để dùng hàm sleep trên Linux

int main() {
  TelemetryPacket_t packet;
  // Chuỗi hex có độ dài 12 ký tự + 1 ký tự '\0' kết thúc chuỗi = 13
  char hex_str[sizeof(TelemetryPacket_t) * 2 + 1] = {0};

  // VÒNG LẶP VÔ HẠN - Giả lập ECU liên tục gửi dữ liệu suốt chuyến đi
  while (1) {
    generate_mock_data(&packet);
    serialize_packet(&packet, hex_str);

    // CHỈ in duy nhất chuỗi Hex sạch, KHÔNG in thêm bất kỳ chữ gì khác!
    printf("%s\n", hex_str);

    // Ép hệ điều hành đẩy dữ liệu ra đường ống ngay lập tức, chống nghẽn đệm
    fflush(stdout);

    // Tạm dừng 1 giây rồi mới gửi gói tin tiếp theo (Chuẩn Linux)
    sleep(1);
  }

  return 0;
}