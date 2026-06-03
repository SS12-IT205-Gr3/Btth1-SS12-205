cart_items = [
    {
        "id": "P001", 
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon", 
        "number": 2, 
        "price": 150000
    }
]

while True:
    print("\n================ SHOPPING CART MENU ================")
    print("[1] Xem chi tiết giỏ hàng và Tổng tiền")
    print("[2] Thêm sản phẩm mới hoặc Tăng số lượng (Chưa làm)")
    print("[3] Cập nhật số lượng sản phẩm")
    print("[4] Xóa sản phẩm khỏi giỏ hàng (Chưa làm)")
    print("[5] Thoát chương trình")
    print("====================================================")
    
    choice = input("Mời bạn chọn chức năng (1-5): ")
    
    if choice == "1":
        if len(cart_items) == 0:
            print("\n[THÔNG BÁO] Giỏ hàng hiện tại đang trống!")
        else:
            print("\n--- CHI TIẾT GIỎ HÀNG ---")
            print("STT | Mã SP | Tên Sản Phẩm              | SL | Đơn Giá     | Thành Tiền")
            print("-" * 75)
            
            total_quantity = 0
            total_amount = 0
            stt = 1  # Biến đếm số thứ tự thủ công
            
            # Duyệt qua từng sản phẩm trong giỏ hàng
            for item in cart_items:
                # Tính toán thành tiền của sản phẩm hiện tại
                subtotal = item["number"] * item["price"]
                
                # Cộng dồn vào tổng giỏ hàng
                total_quantity = total_quantity + item["number"]
                total_amount = total_amount + subtotal
                
                # In ra màn hình (Sử dụng căn lề cơ bản bằng \t hoặc f-string cố định khoảng cách)
                print(f"{stt:<3} | {item['id']:<5} | {item['name']:<25} | {item['number']:<2} | {item['price']:<11} | {subtotal}")
                stt = stt + 1 # Tăng số thứ tự lên 1
                
            print("-" * 75)
            print(f"⇒ Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
            print(f"⇒ TỔNG TIỀN THANH TOÁN: {total_amount}đ")

    elif choice == "3":
        print("\n--- CẬP NHẬT SỐ LƯỢNG SẢN PHẨM ---")
        product_id = input("Nhập Mã sản phẩm muốn thay đổi: ")
        
        new_number_str = input("Nhập số lượng mới: ")
        
        if not new_number_str.isdigit():
            print("[LỖI] Số lượng nhập vào phải là một số nguyên dương!")
        else:
            new_number = int(new_number_str)
            
            if new_number <= 0:
                print("[LỖI] Số lượng phải lớn hơn 0. Thao tác thất bại!")
            else:
                is_found = False
                
                for item in cart_items:
                    if item["id"] == product_id:
                        item["number"] = new_number
                        is_found = True
                        print(f"[THÀNH CÔNG] Đã cập nhật số lượng sản phẩm {product_id} thành {new_number}.")
                        break 
                if is_found == False:
                    print("[LỖI] Mã sản phẩm không tồn tại trong giỏ hàng.")
    elif choice == "4":
        print("\nChức năng này hiện chưa được cài đặt.")
        
    elif choice == "5":
        print("\nCảm ơn bạn đã sử dụng hệ thống. Tạm biệt!")
        break  # Bẻ gãy vòng lặp while True để thoát chương trình
        
    else:
        print("Lựa chọn không hợp lệ! Vui lòng nhập lại số từ 1 đến 5.")