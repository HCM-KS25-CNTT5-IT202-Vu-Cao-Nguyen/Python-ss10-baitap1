cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\n" + "=" * 50)
    print("SHOPEE CART MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")

    try:
        choice = int(input("\nMời bạn chọn chức năng (1-5): "))
    except ValueError:
        print("Lựa chọn không hợp lệ!")
        continue

    if choice == 1:
        print("\nDANH SÁCH GIỎ HÀNG")
        print("-" * 80)
        print(f"{'Mã SP':<10}{'Tên SP':<30}{'SL':<10}{'Đơn Giá':<15}")
        print("-" * 80)

        tong_so_luong = 0
        tong_tien = 0

        for item in cart_items:
            print(
                f"{item[0]:<10}"
                f"{item[1]:<30}"
                f"{item[2]:<10}"
                f"{item[3]:<15,}"
            )

            tong_so_luong += item[2]
            tong_tien += item[2] * item[3]

        print("-" * 80)
        print("Tổng số lượng:", tong_so_luong)
        print("Tổng tiền:", format(tong_tien, ","), "VNĐ")

    elif choice == 2:
        ma_sp = input("Nhập mã sản phẩm: ").strip()
        ten_sp = input("Nhập tên sản phẩm: ").strip()

        try:
            so_luong = int(input("Nhập số lượng: "))
            don_gia = int(input("Nhập đơn giá: "))
        except ValueError:
            print("Số lượng và đơn giá phải là số!")
            continue

        if so_luong <= 0 or don_gia < 0:
            print("Số lượng phải > 0 và đơn giá không được âm!")
            continue

        found = False

        for item in cart_items:
            if item[0] == ma_sp:
                item[2] += so_luong
                found = True
                print("Sản phẩm đã tồn tại. Đã cộng dồn số lượng.")
                break

        if not found:
            cart_items.append([ma_sp, ten_sp, so_luong, don_gia])
            print("Đã thêm sản phẩm mới.")

    elif choice == 3:
        ma_sp = input("Nhập mã sản phẩm cần cập nhật: ").strip()

        try:
            so_luong_moi = int(input("Nhập số lượng mới: "))
        except ValueError:
            print("Số lượng phải là số!")
            continue

        if so_luong_moi <= 0:
            print("Số lượng phải lớn hơn 0!")
            continue

        found = False

        for item in cart_items:
            if item[0] == ma_sp:
                item[2] = so_luong_moi
                found = True
                print("Cập nhật thành công.")
                break

        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == 4:
        ma_sp = input("Nhập mã sản phẩm cần xóa: ").strip()

        found = False

        for item in cart_items:
            if item[0] == ma_sp:
                cart_items.remove(item)
                found = True
                print("Đã xóa sản phẩm.")
                break

        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == 5:
        print("Thoát chương trình.")
        break

    else:
        print("Vui lòng nhập từ 1 đến 5.")