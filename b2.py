playlist = [
    ["M001", "Chung Ta Cua Tuyen Lai", "Son Tung MTP", 240],
    ["M002", "Nao Ca Phe Chu", "Lee Ken", 210]
]

while True:
    print('==================================================')
    print('        HE THONG QUAN LY DANH SACH PHAT           ')
    print('==================================================')
    print('1. Xem chi tiet danh sach phat & Tong thoi luong')
    print('2. Them bai hat moi / Chen vao vi tri bat ky')
    print('3. Xoa bai hat khoi danh sach phat')
    print('4. Sap xep va Trich xuat danh sach')
    print('5. Thoat chuong doan')
    print('==================================================')

    choice = input('Moi ban chon chuuc nang (1-5): ').strip()
    print()

    if choice not in ["1", "2", "3", "4", "5"]:
        print('Vui long nhap tu 1-5 !')
    elif choice == "1":
        if len(playlist) == 0:
            print('Danh sach phat hien dang trong!')
            continue

        total_songs = 0
        total_duration = 0
        print('--- CHI TIET DANH SACH PHAT ---')
        print(f"{'STT':<10} |{'Ma BH':<12} |{'Ten bai hat':<30} |{'Ca si':<20} |{'Thoi luong (s)':<15}")
        print('-'*95)
        
        for i, item in enumerate(playlist, start=1):
            total_songs += 1
            total_duration += item[3]
            print(f"{i:<10} |{item[0]:<12} |{item[1]:<30} |{item[2]:<20} |{item[3]:<15}")
        
        print('-'*95)
        print('Tong so luong bai hat: ', total_songs)
        print('Tong thoi gian phat (giay): ', total_duration)

    elif choice == "2":
        while True:
            song_id = input('Nhap ma bai hat moi: ').strip().upper()
            if not song_id:
                print('Khong duoc de trong!')
                continue
            break

        duplicate = False
        for item in playlist:
            if item[0] == song_id:
                duplicate = True
                print('Ma bai hat da ton tai trong danh sach phat!')
                break
        
        if duplicate:
            continue
        while True:
            song_name = input('Nhap ten bai hat: ').strip()
            if not song_name:
                print('Khong duoc de trong!')
                continue
            break

        while True:
            artist = input('Nhap ten ca si: ').strip()
            if not artist:
                print('Khong duoc de trong!')
                continue
            break

        while True:
            try:
                duration = int(input('Nhap thoi luong bai hat (giay): '))
                if duration <= 0:
                    print('Vui long nhap so nguyen lon hon 0!')
                    continue
                break
            except ValueError:
                print('Vui long nhap so nguyen!')

        new_song = [song_id, song_name, artist, duration]

        print('\n--- Lua chon cach them ---')
        print('1. Them vao cuoi danh sach')
        print('2. Chen vao vi tri chi dinh')
        
        while True:
            sub_choice = input('Moi ban chon (1-2): ').strip()
            if sub_choice not in ["1", "2"]:
                print('Vui long nhap 1 hoac 2!')
                continue
            break

        if sub_choice == "1":
            playlist.append(new_song)
            print('Them bai hat vao cuoi danh sach thanh cong!')
        elif sub_choice == "2":
            while True:
                try:
                    position = int(input(f'Nhap vi tri muon chen (1 den {len(playlist) + 1}): '))
                    if position < 1 or position > len(playlist) + 1:
                        print('Vi tri khong hop le!')
                        continue
                    break
                except ValueError:
                    print('Vui long nhap so nguyen!')
            
            playlist.insert(position - 1, new_song)
            print('Chen bai hat vao vi tri thanh cong!')
    elif choice == "3":
        if len(playlist) == 0:
            print('Danh sach phat hien dang trong!')
            continue

        print('--- Lua chon cach xoa ---')
        print('1. Xoa theo ma bai hat')
        print('2. Xoa theo so thu tu (STT)')
        
        while True:
            sub_choice = input('Moi ban chon (1-2): ').strip()
            if sub_choice not in ["1", "2"]:
                print('Vui long nhap 1 hoac 2!')
                continue
            break

        if sub_choice == "1":
            while True:
                song_id = input('Nhap ma bai hat muon xoa: ').strip().upper()
                if not song_id:
                    print('Khong duoc de trong!')
                    continue
                break
            
            found = False
            for item in playlist:
                if item[0] == song_id:
                    found = True
                    playlist.remove(item)
                    print(f"Da xoa bai hat '{item[1]}' khoi danh sach.")
                    break
            if not found:
                print('Ma bai hat khong ton tai trong danh sach phat!')

        elif sub_choice == "2":
            while True:
                try:
                    position = int(input(f'Nhap so thu tu muon xoa (1 den {len(playlist)}): '))
                    if position < 1 or position > len(playlist):
                        print('Vi tri khong hop le!')
                        continue
                    break
                except ValueError:
                    print('Vui long nhap so nguyen!')
            
            removed_song = playlist.pop(position - 1)
            print(f"Da xoa bai hat '{removed_song[1]}' khoi danh sach.")
    elif choice == "4":
        if len(playlist) == 0:
            print('Danh sach phat hien dang trong!')
            continue

        print('--- Lua chon tinh nang ---')
        print('1. Sap xep danh sach theo Ten bai hat (A-Z)')
        print('2. Nghe thu 3 bai hat dau tien')
        
        while True:
            sub_choice = input('Moi ban chon (1-2): ').strip()
            if sub_choice not in ["1", "2"]:
                print('Vui long nhap 1 hoac 2!')
                continue
            break

        if sub_choice == "1":
            playlist.sort(key=lambda x: x[1])
            print('Danh sach da duoc sap xep theo bang chu cai thanh cong!')
        
        elif sub_choice == "2":
            print('--- DANG PHAT THU 3 BAI HAT DAU TIEN ---')
            trial_list = playlist[:3]
            for i, item in enumerate(trial_list, start=1):
                print(f"Dang phat bai {i}: {item[1]} - {item[2]}")

    elif choice == "5":
        print('Cam on ban da su dung dich vu. Tam biet!')
        break
"""
1. Thông tin cấu trúc dữ liệu và Input/Output
Hệ thống sử dụng danh sách lồng nhau playlist = [] để lưu trữ các bài hát dưới dạng một tập hợp gồm [Mã bài hát (str), Tên bài hát (str), Ca sĩ (str), Thời lượng tính bằng giây (int)]. Dữ liệu đầu vào (Input) bao gồm các lựa chọn menu từ "1" đến "5", thông tin chi tiết của bài hát khi tạo mới, và số thứ tự vị trí khi người dùng muốn chèn hoặc xóa. Dữ liệu đầu ra (Output) là bảng thống kê chi tiết toàn bộ danh sách phát được căn lề ngay ngắn (hiển thị rõ STT, thông tin bài hát, tổng số lượng và tổng thời lượng phát) cùng các dòng văn bản thông báo trạng thái xử lý thành công hoặc cảnh báo lỗi nhập liệu một cách trực quan.

2. Kiểm tra dữ liệu hợp lệ (Validation) và Xử lý bẫy
Để đảm bảo chương trình hoạt động ổn định và không bị crash, hệ thống áp dụng phương thức .strip() giúp loại bỏ khoảng trắng thừa ở hai đầu chuỗi nhập, đồng bộ hóa mã bài hát thành chữ hoa bằng .upper() nhằm tránh sai sót khi đối chiếu dữ liệu, bọc các lệnh ép kiểu int() trong khối try...except ValueError để ngăn chặn lỗi nhập sai định dạng ký tự, và phối hợp sử dụng biến cờ hiệu found = True/False cùng vòng lặp while để kiểm tra chính xác sự tồn tại hoặc trùng lặp của mã bài hát trong danh sách trước khi thực hiện các thao tác chỉnh sửa.
"""