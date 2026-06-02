order_list = []

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")
    choice = input("Nhập lựa chọn: ")

    match choice:
        case "1":
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for i in range(len(order_list)):
                    print(f"{i + 1}. {order_list[i]}")

        case "2":
            while True:
                print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
                print("1. Thêm đơn hàng mới")
                print("2. Sửa đơn hàng theo vị trí")
                print("3. Xóa đơn hàng theo vị trí")
                print("4. Quay lại menu chính")
                choice_case = input("Nhập lựa chọn: ")

                match choice_case:
                    case "1":
                        order_code = input("Nhập mã đơn hàng: ").strip().upper()
                        status = input("Nhập trạng thái đơn hàng: ").strip().upper()
                        order_list.append(f"{order_code} - {status}")

                    case "2":
                        position = input("Nhập vị trí cần sửa: ")
                        if not position.isdigit():
                            print("Vị trí không hợp lệ!")
                            continue
                        position = int(position)

                        if position < 1 or position > len(order_list):
                            print("Không tồn tại đơn hàng ở vị trí này!")
                            continue

                        order_code = input("Nhập mã đơn hàng mới: ").strip().upper()
                        status = input("Nhập trạng thái mới: ").strip().upper()
                        order_list[position - 1] = f"{order_code} - {status}"

                    case "3":
                        position = input("Nhập vị trí cần xóa: ")
                        if not position.isdigit():
                            print("Vị trí không hợp lệ!")
                            continue
                        position = int(position)

                        if position < 1 or position > len(order_list):
                            print("Không tồn tại đơn hàng ở vị trí này!")
                            continue
                        deleted_order = order_list.pop(position - 1)
                        print("Đơn hàng đã xóa:", deleted_order)

                    case "4":
                        break

                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

        case "3":
            pending_count = 0
            delivering_count = 0
            completed_count = 0
            cancelled_count = 0

            for order in order_list:
                status = order.split(" - ")[1]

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

        case "4":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")