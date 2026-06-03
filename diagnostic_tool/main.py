import csv
import os
import sys
from parser import parse_hex_telemetry

def main():
    print("--- DIAGNOSTIC TOOL RUNNING ---")
    
    # Thiết lập đường dẫn tuyệt đối đến file kết quả
    CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
    BASE_DIR = os.path.dirname(CURRENT_DIR)
    csv_file = os.path.join(BASE_DIR, "data", "telemetry_log.csv")
    
    # Tạo thư mục data nếu chưa có
    os.makedirs(os.path.dirname(csv_file), exist_ok=True)
    
    # Khởi tạo file CSV và ghi tiêu đề nếu file chưa tồn tại
    headers = ["Vehicle_ID", "Speed(km/h)", "Engine_Temp(C)", "Airbag", "Brake", "Engine_Check", "Seatbelt"]
    if not os.path.exists(csv_file):
        with open(csv_file, mode='w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(headers)

    print("Nhập chuỗi Hex từ ECU (hoặc chạy pipe từ file C). Nhấn Ctrl+C để dừng.")
    
    # Khối lệnh đọc dữ liệu liên tục từ luồng hệ thống
    try:
        for line in sys.stdin:
            hex_data = line.strip()
            if not hex_data:
                continue
                
            parsed_data = parse_hex_telemetry(hex_data)
            
            if parsed_data:
                # Hiển thị trực quan dữ liệu lên Terminal
                print(f"\n[DATA] Xe: {parsed_data['vehicle_id']} | Vận tốc: {parsed_data['speed_kmh']} km/h | Nhiệt độ: {parsed_data['engine_temp_c']}°C")
                print(f"       Trạng thái -> Phanh: {parsed_data['status']['brake_status']}, Túi khí: {parsed_data['status']['airbag_deployed']}")
                
                # Ghi tức thời vào ổ đĩa thông qua cơ chế xả đệm flush
                with open(csv_file, mode='a', newline='') as f:
                    writer = csv.writer(f)
                    writer.writerow([
                        parsed_data['vehicle_id'],
                        parsed_data['speed_kmh'],
                        parsed_data['engine_temp_c'],
                        parsed_data['status']['airbag_deployed'],
                        parsed_data['status']['brake_status'],
                        parsed_data['status']['engine_warning'],
                        parsed_data['status']['seatbelt_fastened']
                    ])
                    f.flush()  # Xả thẳng dữ liệu xuống file
                    
    except KeyboardInterrupt:
        print("\nĐã dừng bộ chẩn đoán dữ liệu xe.")
    except Exception as e:
        print(f"\nCó lỗi xảy ra: {e}")

if __name__ == "__main__":
    main()