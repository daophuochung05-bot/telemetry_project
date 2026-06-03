import struct
import re

def parse_hex_telemetry(hex_string):
    try:
        # Sử dụng Regex để chỉ tìm và giữ lại các ký tự Hex hợp lệ (A-F, a-f, 0-9)
        clean_hex = "".join(re.findall(r'[0-9a-fA-F]', hex_string))
        
        # Nếu chuỗi sau khi làm sạch không đủ độ dài 12 ký tự ký tự Hex (tương đương 6 bytes)
        # hoặc nếu ban đầu nó chứa các từ tiêu đề như "Packet", ta sẽ bỏ qua không parse
        if len(clean_hex) != 12 or "Packet" in hex_string:
            return None
            
        # Chuyển chuỗi Hex sạch thành chuỗi Bytes thô
        raw_bytes = bytes.fromhex(clean_hex)
        
        # Giải mã bằng thư viện struct
        vehicle_id, speed, engine_temp, status_byte = struct.unpack('<BHHB', raw_bytes)
        
        # Bóc tách Bit-field
        status = {
            "airbag_deployed":  (status_byte & 0x01),       
            "brake_status":     (status_byte & 0x02) >> 1,  
            "engine_warning":   (status_byte & 0x04) >> 2,  
            "seatbelt_fastened":(status_byte & 0x08) >> 3   
        }
        
        return {
            "vehicle_id": hex(vehicle_id),
            "speed_kmh": speed,
            "engine_temp_c": engine_temp,
            "status": status
        }
    except Exception as e:
        # Ẩn bớt log lỗi nếu chuỗi truyền vào hoàn toàn là văn bản thuần không phải Hex
        return None