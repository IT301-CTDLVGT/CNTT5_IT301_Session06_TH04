"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi. Điểm dừng đánh số từ 1 khi giao tiếp với tài xế.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch, không dùng insert, pop(i), reverse, [::-1], reversed.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    """Chèn điểm dừng vào vị trí pos (1 đến len(route) + 1), trả về số điểm phải dịch sang phải.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len + 1>"). Thêm một ô ở cuối rồi dịch từ cuối về vị trí cần chèn."""
    old_len = len(route)
    max_pos = old_len + 1
    if pos < 1 or pos > max_pos:
        raise ValueError(f"Vị trí phải từ 1 đến {max_pos}")

    clean_name = check_name(name)
    target_idx = pos - 1

    # Mở rộng thêm 1 ô ở cuối rồi dịch ngược từ cuối về vị trí chèn để không ghi đè dữ liệu
    route.append("")
    shifted_count = 0
    for idx in range(old_len, target_idx, -1):
        route[idx] = route[idx - 1]
        shifted_count += 1

    route[target_idx] = clean_name
    return shifted_count


def remove_stop(route, pos):
    """Xóa điểm dừng ở vị trí pos (1 đến len(route)), trả về (tên điểm đã xóa, số điểm phải dịch sang trái).
    Lộ trình rỗng hoặc vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>"). Dịch rồi bỏ ô cuối bằng pop()."""
    total_stops = len(route)
    if pos < 1 or pos > total_stops:
        raise ValueError(f"Vị trí phải từ 1 đến {total_stops}")

    target_idx = pos - 1
    removed_name = route[target_idx]

    # Dịch từng phần tử từ sau vị trí xóa sang trái một ô
    shifted_count = 0
    for idx in range(target_idx, total_stops - 1):
        route[idx] = route[idx + 1]
        shifted_count += 1

    route.pop()
    return removed_name, shifted_count


def reverse_range(route, i, j):
    """Đảo ngược đoạn route[i..j] (chỉ số tính từ 0, gồm cả hai đầu) tại chỗ bằng hai chỉ số; trả về số lần đổi chỗ."""
    left_idx = i
    right_idx = j
    swap_count = 0

    # Đổi chỗ đối xứng từ hai đầu đoạn tiến dần vào giữa
    while left_idx < right_idx:
        route[left_idx], route[right_idx] = route[right_idx], route[left_idx]
        left_idx += 1
        right_idx -= 1
        swap_count += 1

    return swap_count


def reverse_route(route):
    """Đảo ngược cả lộ trình tại chỗ, trả về số lần đổi chỗ."""
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình để bắt đầu từ điểm dừng thứ k (1 đến len(route)); các điểm trước nó chuyển xuống cuối, giữ thứ tự.
    Tại chỗ, không cắt lát, không tạo list mới: đảo đoạn đầu, đảo đoạn sau, rồi đảo cả list. Trả về số lần đổi chỗ.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>")."""
    total_stops = len(route)
    if k < 1 or k > total_stops:
        raise ValueError(f"Vị trí phải từ 1 đến {total_stops}")

    split_idx = k - 1
    if split_idx == 0:
        return 0

    # Thuật toán ba lần đảo đoạn tại chỗ: đảo đoạn đầu, đảo đoạn sau, rồi đảo toàn bộ
    swaps_first = reverse_range(route, 0, split_idx - 1)
    swaps_second = reverse_range(route, split_idx, total_stops - 1)
    swaps_all = reverse_range(route, 0, total_stops - 1)
    return swaps_first + swaps_second + swaps_all
