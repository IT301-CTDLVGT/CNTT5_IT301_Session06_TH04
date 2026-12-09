"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    raw_text = input(prompt).strip()
    try:
        return int(raw_text)
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")


def show_route(route):
    """In lộ trình dạng '1. Điểm A -> 2. Điểm B -> ...'; rỗng thì báo lộ trình trống."""
    if not route:
        print("Lộ trình trống.")
        return
    formatted_stops = [f"{idx}. {stop_name}" for idx, stop_name in enumerate(route, start=1)]
    print(" -> ".join(formatted_stops))


def reorder_menu(route):
    """Chức năng 4, menu phụ: 1 đảo ngược lộ trình, 2 xoay bắt đầu từ điểm thứ k."""
    print("1. Đảo ngược lộ trình  2. Bắt đầu từ điểm thứ k")
    sub_choice = input("Chọn thao tác: ").strip()

    if sub_choice == "1":
        swap_count = reverse_route(route)
        print(f"Đã đảo ngược ({swap_count} lần đổi chỗ).")
    elif sub_choice == "2":
        try:
            start_pos = read_pos("Bắt đầu từ điểm thứ: ")
            swap_count = rotate_route(route, start_pos)
            print(f"Đã xoay ({swap_count} lần đổi chỗ).")
        except ValueError as error:
            print(f"Lỗi: {error}")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_route(route)
        elif choice == "2":
            try:
                pos = read_pos("Vị trí chèn: ")
                stop_name = input("Tên điểm dừng: ")
                shifted_count = insert_stop(route, pos, stop_name)
                print(f"Đã chèn vào vị trí {pos} (dịch {shifted_count} điểm).")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                pos = read_pos("Vị trí xóa: ")
                removed_name, shifted_count = remove_stop(route, pos)
                print(f"Đã xóa {removed_name} (dịch {shifted_count} điểm).")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            reorder_menu(route)
        elif choice == "5":
            print("Chúc tài xế giao hàng thuận lợi!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
