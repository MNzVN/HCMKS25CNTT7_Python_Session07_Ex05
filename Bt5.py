raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "

while True:
    print("\n===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====")
    print("1. Hiển thị chuỗi mã vạch gốc")
    print("2. Giải mã và in báo cáo kiểm kê")
    print("3. Tra cứu nhanh theo đuôi Serial")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    if choice == "1":
        print("\nDữ liệu gốc:")
        print(raw_batch)

    elif choice == "2":
        products = raw_batch.split(";")

        valid_count = 0
        total_count = len(products)

        print(
            f"\n{'MÃ SP':<10}"
            f"{'XUẤT XỨ':<10}"
            f"{'NĂM SX':<10}"
            f"{'SERIAL':<10}"
            f"{'TRẠNG THÁI'}"
        )

        for product in products:
            product = product.strip().upper()

            product_type, country, year, serial = product.split("-")

            year = "20" + year

            if serial.isdigit():
                status = "Pass"
                valid_count += 1
            else:
                status = "Lỗi Serial - Reject"

            print(
                f"{product_type:<10}"
                f"{country:<10}"
                f"{year:<10}"
                f"{serial:<10}"
                f"{status}"
            )

        print(
            f"\nĐã giải mã thành công {valid_count} sản phẩm hợp lệ / Tổng số {total_count} sản phẩm."
        )

    elif choice == "3":
        search_serial = input("Nhập 2 số cuối Serial: ").strip()

        products = raw_batch.split(";")

        found = False

        for product in products:
            product = product.strip().upper()

            product_type, country, year, serial = product.split("-")

            if serial[-2:] == search_serial:
                print("\nTìm thấy sản phẩm:")
                print(
                    f"Mã SP: {product_type} | "
                    f"Xuất xứ: {country} | "
                    f"Năm SX: 20{year} | "
                    f"Serial: {serial}"
                )
                found = True

        if not found:
            print("Không tìm thấy sản phẩm phù hợp.")

    elif choice == "4":
        print("Đóng ca kiểm kho. Chào tạm biệt!")
        break

    else:
        print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")