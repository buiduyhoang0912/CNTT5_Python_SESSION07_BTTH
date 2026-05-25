raw_input = "   nGuyen vaN aN  ;  2004   "
check = 0 
while check != 4 : 
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====\n" \
    "1. Hiển thị chuỗi dữ liệu gốc \n" \
    "2. Chuẩn hóa Họ tên và giới tính \n" \
    "3. Tạo Mã ID và Email tự động \n" \
    "4. Thoát chương trình \n" 
    f"{"="*38}\n"
    )
    check = input("Nhập lựa chọn của bạn : ")
    match check : 
        case "1" : 
            print(f"\n=== HIỂN THỊ DỮ LIỆU GỐC ===\n")
            print(f"{raw_input}")
        case "2" :
            print(f"\n === KẾT QUẢ CỦA CHUẨN HÓA DỮ LIỆU ===\n")
            a = raw_input.strip().split(";")
            tuoi = 2026 - int(a[1])
            print(f"- Họ và tên : {a[0].strip().title()}")
            print(f"- Tuổi hiện tại : {tuoi}")
        case "3" : 
            print(f"\n{"="*38}")
            print("\n === THẺ THÀNH VIÊN MỚI ===\n")
            print(f"{"="*38}\n")
            a = raw_input.strip().split(";")
            b = a[0].strip().split(" ")
            c = a[0].strip()
            tuoi = 2026 - int(a[1].strip())
            ma1 = b[-1].strip().upper()
            ma3 = b[-1].strip().lower()
            print(f"Họ và tên  : {a[0].strip().title()}")
            print(f"Mã ID : {ma1}{tuoi} ")
            print(f"Email : {c[0].lower()}{b[1][0].lower()}{ma3}@gmail.com")
            print(f"\n{"="*38}")
        case "4" : 
            print("\n Chương trình đã kết thúc !")
            break 
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

