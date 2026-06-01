import json
import os

# Khởi tạo danh sách cầu thủ rỗng
players = []

# Hàm hỗ trợ tính toán
def tinh_diem(ban_thang, kien_tao):
    return (ban_thang * 2) + kien_tao

def xep_danh_hieu(diem):
    if diem > 40:
        return "Vàng"
    elif diem > 20:
        return "Bạc"
    else:
        return "Đồng"

# Vòng lặp menu chính
while True:
    print("+--------------------------------------------------+")
    print("|            HỆ THỐNG QUẢN LÝ CẦU THỦ              |")
    print("+--------------------------------------------------+")
    print("| 1. Hiển thị danh sách cầu thủ                    |")
    print("| 2. Thêm mới cầu thủ                              |")
    print("| 3. Cập nhật thông tin cầu thủ                    |")
    print("| 4. Xoá cầu thủ                                   |")
    print("| 5. Tìm kiếm cầu thủ                              |")
    print("| 6. Sắp xếp danh sách cầu thủ                     |")
    print("| 7. Thống kê cầu thủ theo danh hiệu               |")
    print("| 8. Hiển thị CT có điểm/danh hiệu cao nhất & thấp |")
    print("| 0. Thoát                                         |")
    print("+--------------------------------------------------+")
    
    choice = input("> Nhập lựa chọn: ").strip()

    match choice:
        
        # Chức năng 1: Hiển thị danh sách cầu thủ
        case "1":
            print()
            if len(players) == 0:
                if os.path.exists("data.json"):
                    with open("data.json", "r", encoding="utf-8") as f:
                        players = json.load(f)
                    print("[!] Đã nạp dữ liệu từ file data.json thành công.")
                else:
                    print("Danh sách hiện đang trống và không tìm thấy file data.json.")
            
            if len(players) > 0:
                print(f"| {'MÃ CT':<6} | {'TÊN CẦU THỦ':<20} | {'SỐ TRẬN':<8} | {'BÀN THẮNG':<10} | {'KIẾN TẠO':<9} | {'ĐIỂM':<5} | {'DANH HIỆU':<10} |")
                print("-" * 85)
                for p in players:
                    print(f"| {p['ma_ct']:<6} | {p['ten']:<20} | {p['so_tran']:<8} | {p['ban_thang']:<10} | {p['kien_tao']:<9} | {p['diem_thanh_tich']:<5} | {p['danh_hieu']:<10} |")
            print()

        # Chức năng 2: Thêm mới cầu thủ
        case "2":
            print()
            while True:
                ma_ct = input("- Nhập Mã CT: ").strip().upper()
                
                # Kiểm tra trùng lặp
                is_duplicate = False
                for p in players:
                    if p['ma_ct'] == ma_ct:
                        is_duplicate = True
                        break
                        
                if is_duplicate:
                    print("  [!] Mã CT đã tồn tại. Vui lòng nhập mã khác!")
                elif ma_ct == "":
                    print("  [!] Mã CT không được để trống!")
                else:
                    break

            ten = input("- Nhập Tên Cầu Thủ: ").strip().title()

            # Bẫy lỗi nhập số
            while True:
                try:
                    so_tran = int(input("- Nhập Số trận (>=0): "))
                    ban_thang = int(input("- Nhập Bàn thắng (>=0): "))
                    kien_tao = int(input("- Nhập Kiến tạo (>=0): "))
                    
                    if so_tran >= 0 and ban_thang >= 0 and kien_tao >= 0:
                        break
                    else:
                        print("  [!] Các chỉ số phải lớn hơn hoặc bằng 0!")
                except ValueError:
                    print("  [!] Dữ liệu không hợp lệ. Vui lòng chỉ nhập số nguyên!")

            # Tính toán
            diem = tinh_diem(ban_thang, kien_tao)
            danh_hieu = xep_danh_hieu(diem)
            
            # Thêm vào danh sách
            new_player = {
                "ma_ct": ma_ct, "ten": ten, "so_tran": so_tran, 
                "ban_thang": ban_thang, "kien_tao": kien_tao, 
                "diem_thanh_tich": diem, "danh_hieu": danh_hieu
            }
            players.append(new_player)
            print(f"=> Đã thêm cầu thủ {ten} thành công!")
            print()

        # Chức năng 3: Cập nhật thông tin
        case "3":
            print()
            search_id = input("- Nhập Mã CT cần cập nhật: ").strip().upper()
            found_index = -1
            
            for i in range(len(players)):
                if players[i]['ma_ct'] == search_id:
                    found_index = i
                    break
                    
            if found_index == -1:
                print("[!] Không tìm thấy cầu thủ mang mã này.")
            else:
                print(f"Đang cập nhật chỉ số cho: {players[found_index]['ten']}")
                while True:
                    try:
                        new_ban = int(input("  - Nhập số Bàn thắng mới: "))
                        new_kien_tao = int(input("  - Nhập số Kiến tạo mới: "))
                        if new_ban >= 0 and new_kien_tao >= 0:
                            break
                        else:
                            print("    [!] Chỉ số phải >= 0!")
                    except ValueError:
                        print("    [!] Vui lòng nhập số nguyên!")
                        
                players[found_index]['ban_thang'] = new_ban
                players[found_index]['kien_tao'] = new_kien_tao
                players[found_index]['diem_thanh_tich'] = tinh_diem(new_ban, new_kien_tao)
                players[found_index]['danh_hieu'] = xep_danh_hieu(players[found_index]['diem_thanh_tich'])
                print("=> Đã cập nhật thành công!")
            print()

        # Chức năng 4: Xoá cầu thủ
        case "4":
            print()
            search_id = input("- Nhập Mã CT cần xóa: ").strip().upper()
            found_index = -1
            
            for i in range(len(players)):
                if players[i]['ma_ct'] == search_id:
                    found_index = i
                    break
                    
            if found_index == -1:
                print("[!] Không tìm thấy cầu thủ mang mã này.")
            else:
                confirm = input(f"Bạn có chắc muốn xóa {players[found_index]['ten']}? (y/n): ").strip().lower()
                if confirm == 'y':
                    deleted_player = players.pop(found_index)
                    print(f"=> Đã xóa cầu thủ {deleted_player['ten']}.")
                else:
                    print("=> Đã hủy thao tác xóa.")
            print()

        # Chức năng 5: Tìm kiếm cầu thủ
        case "5":
            print()
            keyword = input("- Nhập Mã CT hoặc Tên cần tìm: ").strip().lower()
            found_list = []
            
            for p in players:
                if keyword in p['ma_ct'].lower() or keyword in p['ten'].lower():
                    found_list.append(p)
                    
            if len(found_list) == 0:
                print("Không tìm thấy kết quả phù hợp.")
            else:
                print("--- KẾT QUẢ TÌM KIẾM ---")
                for p in found_list:
                    print(f"Mã: {p['ma_ct']} | Tên: {p['ten']} | Bàn thắng: {p['ban_thang']} | Điểm: {p['diem_thanh_tich']} | Danh hiệu: {p['danh_hieu']}")
            print()

        # Chức năng 6: Sắp xếp
        case "6":
            print()
            print("  1. Sắp xếp theo Điểm thành tích giảm dần")
            print("  2. Sắp xếp theo Bàn thắng giảm dần")
            sort_choice = input("  > Chọn cách sắp xếp (1-2): ").strip()
            
            if sort_choice == "1":
                players.sort(key=lambda x: x['diem_thanh_tich'], reverse=True)
                print("=> Đã sắp xếp theo Điểm thành tích giảm dần. Vui lòng chọn chức năng 1 để xem.")
            elif sort_choice == "2":
                players.sort(key=lambda x: x['ban_thang'], reverse=True)
                print("=> Đã sắp xếp theo Bàn thắng giảm dần. Vui lòng chọn chức năng 1 để xem.")
            else:
                print("Lựa chọn không hợp lệ.")
            print()

        # Chức năng 7 (Gộp 7 & 8 của đề bài): Thống kê số lượng danh hiệu
        case "7":
            print()
            count_vang = 0
            count_bac = 0
            count_dong = 0
            
            for p in players:
                if p['danh_hieu'] == "Vàng": count_vang += 1
                elif p['danh_hieu'] == "Bạc": count_bac += 1
                elif p['danh_hieu'] == "Đồng": count_dong += 1
                
            print("--- THỐNG KÊ CẦU THỦ THEO DANH HIỆU ---")
            print(f"- Danh hiệu VÀNG : {count_vang} cầu thủ")
            print(f"- Danh hiệu BẠC  : {count_bac} cầu thủ")
            print(f"- Danh hiệu ĐỒNG : {count_dong} cầu thủ")
            print()

        # Chức năng 8 (Là chức năng 9 của đề bài): Max/Min
        case "8":
            print()
            if len(players) == 0:
                print("Danh sách đang trống.")
            else:
                max_score = max([p['diem_thanh_tich'] for p in players])
                min_score = min([p['diem_thanh_tich'] for p in players])
                
                print(f"--- CẦU THỦ CÓ NHIỀU DANH HIỆU / ĐIỂM CAO NHẤT ({max_score} điểm) ---")
                for p in players:
                    if p['diem_thanh_tich'] == max_score:
                        print(f"  + {p['ma_ct']} - {p['ten']}")
                        
                print(f"\n--- CẦU THỦ CÓ ÍT DANH HIỆU / ĐIỂM THẤP NHẤT ({min_score} điểm) ---")
                for p in players:
                    if p['diem_thanh_tich'] == min_score:
                        print(f"  + {p['ma_ct']} - {p['ten']}")
            print()

        # Chức năng 0 (Thoát)
        case "0":
            print()
            print("Đã đóng hệ thống. Tạm biệt!")
            print()
            break

        case _:
            print()
            print("[!] Lựa chọn không hợp lệ, vui lòng nhập lại!")
            print()