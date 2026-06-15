# Dữ liệu từ API: (Tên, Số trận, MMR)
player_records = [
    ("Levi", 120, 2500),       # Dữ liệu chuẩn
    ("SofM", 150),             # Lỗi API: Thiếu trường MMR
    ("Optimus", 100, "N/A"),   # Lỗi dữ liệu: MMR là chữ "N/A"
    ("Kiaya", 110, 2600)       # Tuyển thủ phía sau để kiểm tra tính liên tục
]

# Hàm tính toán điểm thưởng độc lập (Đảm bảo tính Modular và nguyên tắc DRY)
def calculate_bonus(matches, mmr):
    # Ép kiểu dữ liệu sang số nguyên
    int_matches = int(matches)
    int_mmr = int(mmr)
    
    # Công thức tính thưởng chuẩn: Bonus RP = (Matches * 10) + (MMR * 0.5)
    bonus_rp = (int_matches * 10) + (int_mmr * 0.5)
    return bonus_rp


# Hàm xử lý danh sách hệ thống và hiển thị kết quả
def process_end_of_season_bonus(records_list):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in records_list:
        # Debug: Giúp kiểm tra tuyển thủ nào đang được xử lý trong vòng lặp
        # print("Đang xử lý:", record) 
        
        try:
            # Lấy tên tuyển thủ (luôn ở vị trí đầu tiên)
            player_name = record[0]
            
            # Kiểm tra và lấy dữ liệu số trận và MMR
            matches = record[1]
            mmr = record[2]  # Vị trí dễ xảy ra IndexError nếu Tuple thiếu phần tử
            
            # Gọi hàm tính toán
            bonus = calculate_bonus(matches, mmr)
            print(f"Tuyển thủ {player_name} nhận được {bonus} RP")
            
        except IndexError:
            # Bẫy lỗi thiếu thông tin trong Tuple dữ liệu
            player_name = record[0]  # Vẫn lấy được tên vì index 0 luôn có
            print(f"{player_name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue  # Bỏ qua và tiếp tục vòng lặp
            
        except ValueError:
            # Bẫy lỗi ép kiểu dữ liệu MMR không phải là số (như "N/A")
            player_name = record[0]
            print(f"{player_name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue  # Bỏ qua và tiếp tục vòng lặp

# Chạy hệ thống trao thưởng
process_end_of_season_bonus(player_records)