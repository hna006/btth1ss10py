cart_items = [
    ["P001", "Điện thoại iPhone 15", 1, 25000000],
    ["P002", "Ốp lưng Silicon", 2, 150000]
]
while True:
    print("===== HỆ THỐNG QUẢN LÝ GIỎ HÀNG SHOPEE =====")
    print("1. Xem chi tiết giỏ hàng và Tổng tiền")
    print("2. Thêm sản phẩm mới hoặc Tăng số lượng")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    print("=============================================")
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    match choice:
        case "1":
            if len(cart_items) == 0:
                print("Giỏ hàng hiện đang trống.\n")
            else:
                print("{:<10} {:<25} {:>10} {:>15}".format("Mã SP", "Tên sản phẩm", "Số lượng", "Đơn giá"))
                total_quantity = 0
                total_price = 0
                for item in cart_items:
                    print("{:<10} {:<25} {:>10} {:>15,}".format(item[0], item[1], item[2], item[3]))
                    total_quantity += item[2]
                    total_price += item[2] * item[3]
                print(f"\nTổng số lượng: {total_quantity}")
                print(f"Tổng tiền: {total_price:,} VNĐ\n")

        case "2":
            product_id = input("Nhập mã sản phẩm: ").strip().upper()
            product_name = input("Nhập tên sản phẩm: ").strip()
            try:
                quantity = int(input("Nhập số lượng: ").strip())
                price = int(input("Nhập đơn giá: ").strip())
            except ValueError:
                print("Lỗi: Số lượng và đơn giá phải là số nguyên!\n")
                continue

            if quantity <= 0 or price <= 0:
                print("Lỗi: Số lượng và đơn giá phải lớn hơn 0!\n")
                continue

            found = False
            for item in cart_items:
                if item[0] == product_id:
                    item[2] += quantity
                    found = True
                    print(f"Đã cập nhật số lượng cho sản phẩm {product_id}.\n")
                    break
            if not found:
                cart_items.append([product_id, product_name, quantity, price])
                print(f"Đã thêm sản phẩm {product_id} vào giỏ hàng.\n")

        case "3":
            product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            try:
                new_quantity = int(input("Nhập số lượng mới: ").strip())
            except ValueError:
                print("Lỗi: Số lượng phải là số nguyên!\n")
                continue

            if new_quantity <= 0:
                print("Lỗi: Số lượng phải lớn hơn 0!\n")
                continue

            found = False
            for item in cart_items:
                if item[0] == product_id:
                    item[2] = new_quantity
                    found = True
                    print(f"Đã cập nhật số lượng cho sản phẩm {product_id}.\n")
                    break
            if not found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.\n")

        case "4":
            product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            found = False
            for item in cart_items:
                if item[0] == product_id:
                    cart_items.remove(item)
                    found = True
                    print(f"Đã xóa sản phẩm {product_id} khỏi giỏ hàng.\n")
                    break
            if not found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.\n")

        case "5":
            print("Thoát chương trình. Cảm ơn bạn đã sử dụng hệ thống!\n")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!\n")
