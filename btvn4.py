order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]
choie = '0'
while True:
    choice = input('''===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Cập nhật danh sách đơn hàng
3. Thống kê đơn hàng theo trạng thái
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn (1-4): ''')
    if choice =='1':
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for i in range(len(order_list)):
                print(f"{i+1}. {order_list[i]}")
    elif choice == "2":

        while True:
            
            sub_choice = input('''----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
1. Thêm đơn hàng mới
2. Sửa đơn hàng theo vị trí
3. Xóa đơn hàng theo vị trí
4. Quay lại menu chính 
================================================
Nhập lựa chọn của bạn (1-4): ''').strip()

            if sub_choice == "1":

                order_code = input(
                    "Nhập mã đơn hàng: "
                ).strip().upper()

                order_status = input(
                    "Nhập trạng thái: "
                ).strip().upper()

                new_order = order_code + " - " + order_status

                order_list.append(new_order)

                print("Thêm đơn hàng thành công!")

            elif sub_choice == "2":

                try:
                    position = int(
                        input("Nhập vị trí cần sửa: ")
                    )

                    index = position - 1

                    if index >= 0 and index < len(order_list):

                        order_code = input(
                            "Nhập mã mới: "
                        ).strip().upper()

                        order_status = input(
                            "Nhập trạng thái mới: "
                        ).strip().upper()

                        update_order = (
                            order_code + " - " + order_status
                        )

                        order_list[index] = update_order

                        print("Cập nhật thành công!")

                    else:
                        print(
                            "Không tồn tại đơn hàng ở vị trí này!"
                        )

                except:
                    print("Vị trí không hợp lệ!")

            elif sub_choice == "3":

                try:
                    position = int(
                        input("Nhập vị trí cần xóa: ")
                    )

                    index = position - 1

                    if index >= 0 and index < len(order_list):

                        deleted_order = order_list.pop(index)

                        print(
                            "Đã xóa:",
                            deleted_order
                        )

                    else:
                        print(
                            "Không tồn tại đơn hàng ở vị trí này!"
                        )

                except:
                    print("Vị trí không hợp lệ!")

            elif sub_choice == "4":
                break

            else:
                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập lại!"
                )
    elif choice == "3":
        pending_count = 0
        delivering_count = 0
        completed_count = 0
        cancelled_count = 0
        for order in order_list:
            parts = order.split(" - ")
            status = parts[1]
            if status == "PENDING":
                pending_count += 1
            elif status == "DELIVERING":
                delivering_count += 1
            elif status == "COMPLETED":
                completed_count += 1
            elif status == "CANCELLED":
                cancelled_count += 1

        print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
        print("PENDING:", pending_count)
        print("DELIVERING:", delivering_count)
        print("COMPLETED:", completed_count)
        print("CANCELLED:", cancelled_count)
        print("Tổng số đơn hàng:", len(order_list))
    elif choice == "4":
        print("Hệ thống ghi nhận du lieu hoàn tất. Tạm biệt!")
        break
    else:
        print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")