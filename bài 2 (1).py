# Hồ sơ có 3 thông tin ("Levi", 120, 2500) ứng với vị trí [0], [1], [2], nên lấy p[2] (MMR) thành công
# Sập ở dòng: b = (m * 10) + (int(r) * 0.5) (Cụ thể là tại chỗ int(r))
# Giúp ta biết chính xác chương trình đang làm việc đến tuyển thủ nào thì bị sập. Dòng chữ cuối cùng in ra trước khi báo lỗi chính là "thủ phạm" gây lỗi.
# nên đổi tên thành tuwfcos nghĩa 
player_records = [
    ("Levi", 120, 2500),      
    ("SofM", 150),           
    ("Optimus", 100, "N/A")   
]
def calculate_bonus(matches, mmr):
    return (matches * 10) + (int(mmr) * 0.5)
def process_bonus_payout(dataset):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in dataset:
        try:
            name = record[0]
            matches = record[1]

            mmr = record[2]
            bonus = calculate_bonus(matches, mmr)
            print(f"Tuyển thủ {name} nhận được {bonus} RP")
            
        except IndexError:
            print(f"Tuyển thủ {name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi - Dữ liệu MMR không hợp lệ!")
        continue
    print("--- HOÀN TẤT ---")

process_bonus_payout(player_records)