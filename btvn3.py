order_list = ["GE001", "GE002", "GE003"]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    
    choice = input("> Mời bạn chọn chức năng (1-4): ").strip()
    
    if not choice.isdigit() or int(choice) not in range(1, 5):
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
        
    if choice == "1":
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng:")
            for order in range(len(order_list)):
                    print(f"{order + 1}. {order_list[order]}")
                
    elif choice == "2":
        new_order = input("Nhập mã đơn hàng mới: ").strip().upper()
        order_list.append(new_order)
        print("Thêm đơn hàng mới thành công.")
        
    elif choice == "3":
        delete_order = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
        if delete_order in order_list:
            order_list.remove(delete_order)
            print(f"Đã xóa đơn hàng {delete_order}.")
        else:
            print("Không tìm thấy mã đơn hàng cần xóa.")
            
    elif choice == "4":
        print("Thoát chương trình.")
        break