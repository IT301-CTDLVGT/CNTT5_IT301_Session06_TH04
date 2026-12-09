# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem lộ trình** | Không có (`route`: `list[str]`) | In `1. <điểm 1> -> 2. <điểm 2> -> ...` (ví dụ: `1. Kho Quận 1 -> 2. Chợ Bến Thành -> ...`) | Lộ trình rỗng: in `Lộ trình trống.` |
| **2. Chèn điểm dừng** | `pos`: `str` chuyển thành `int` (từ `1` đến `n + 1`); `name`: `str` (1–40 ký tự sau khi cắt khoảng trắng) | Tự mở rộng cuối list, dịch ngược từ cuối về vị trí chèn (Bẫy 2), in `Đã chèn vào vị trí <i> (dịch <k> điểm).` (Bẫy 1: chèn cuối dịch `0`, chèn đầu dịch `n`) | Vị trí không phải số nguyên (Bẫy 5): `Lỗi: Vị trí phải là số nguyên`<br>Vị trí `< 1` hoặc `> n + 1` (Bẫy 5): `Lỗi: Vị trí phải từ 1 đến <n + 1>`<br>Tên rỗng / toàn khoảng trắng / > 40 ký tự (Bẫy 5): `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự` |
| **3. Xóa điểm dừng** | `pos`: `str` chuyển thành `int` (từ `1` đến `n`) | Lưu tên bị xóa, dịch trái từ vị trí xóa ra cuối (Bẫy 2), bỏ ô cuối bằng `pop()`, in `Đã xóa <tên> (dịch <k> điểm).` (Bẫy 1: xóa cuối dịch `0`, xóa đầu dịch `n - 1`) | Vị trí không phải số nguyên (Bẫy 5): `Lỗi: Vị trí phải là số nguyên`<br>Vị trí ngoài `[1, n]` hoặc lộ trình rỗng (`n = 0`) (Bẫy 5): `Lỗi: Vị trí phải từ 1 đến <n>` (khi rỗng in `Lỗi: Vị trí phải từ 1 đến 0`) |
| **4.1. Đảo ngược lộ trình** | Chọn menu phụ `"1"` (`str`) | Đảo toàn bộ lộ trình tại chỗ bằng hai chỉ số; in `Đã đảo ngược (<k> lần đổi chỗ).` | Lộ trình rỗng hoặc 1 điểm: giữ nguyên, in `Đã đảo ngược (0 lần đổi chỗ).` |
| **4.2. Bắt đầu từ điểm thứ k (Xoay)** | Chọn menu phụ `"2"` (`str`); `k`: `str` chuyển thành `int` (từ `1` đến `n`) | Xoay tại chỗ bằng ba lần đảo đoạn; in `Đã xoay (<m> lần đổi chỗ).` (Bẫy 3: `k = 1` giữ nguyên, `k = n` đưa điểm cuối lên đầu; Bẫy 4: 200.000 điểm hoàn thành < 2 giây) | `k` không phải số nguyên (Bẫy 5): `Lỗi: Vị trí phải là số nguyên`<br>`k` ngoài `[1, n]` hoặc lộ trình rỗng (Bẫy 5): `Lỗi: Vị trí phải từ 1 đến <n>` |
| **Menu phụ sai** | Chuỗi khác `"1"`, `"2"` (`str`) | — | Bẫy 5: `Lựa chọn không hợp lệ.` |
| **5. Thoát** | Chọn `"5"` (`str`) | In `Chúc tài xế giao hàng thuận lợi!` và dừng chương trình | — |
| **Menu chính sai** | Chuỗi khác `"1"`..`"5"` (`str`) | — | Bẫy 5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

### Luồng chính (`main.py`)

```text
1. Khởi tạo route = make_route() (bản sao 5 điểm dừng mẫu).
2. Lặp vô hạn:
   a. Gọi show_menu() để in menu 1-5.
   b. Đọc choice = input("Chọn chức năng (1-5): ").strip().
   c. Nếu choice == "1":
        In lộ trình dạng "1. Điểm 1 -> 2. Điểm 2 -> ..." (nếu rỗng in "Lộ trình trống.").
      Ngược lại nếu choice == "2":
        Trong khối try:
          - pos = read_pos("Vị trí chèn: ")
          - stop_name = input("Tên điểm dừng: ")
          - shifted = insert_stop(route, pos, stop_name)
          - In "Đã chèn vào vị trí <pos> (dịch <shifted> điểm)."
        Bắt ValueError as e: in "Lỗi: " + str(e).
      Ngược lại nếu choice == "3":
        Trong khối try:
          - pos = read_pos("Vị trí xóa: ")
          - removed_name, shifted = remove_stop(route, pos)
          - In "Đã xóa <removed_name> (dịch <shifted> điểm)."
        Bắt ValueError as e: in "Lỗi: " + str(e).
      Ngược lại nếu choice == "4":
        In menu phụ "1. Đảo ngược lộ trình  2. Bắt đầu từ điểm thứ k", đọc sub_choice:
          - "1": swaps = reverse_route(route), in "Đã đảo ngược (<swaps> lần đổi chỗ)."
          - "2": trong khối try: đọc k = read_pos(...), swaps = rotate_route(route, k),
                 in "Đã xoay (<swaps> lần đổi chỗ)."; bắt ValueError in "Lỗi: " + str(e).
          - Khác: in "Lựa chọn không hợp lệ.".
      Ngược lại nếu choice == "5":
        In "Chúc tài xế giao hàng thuận lợi!" và thoát vòng lặp (break).
      Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.".
```

### Luồng các thao tác cốt lõi (`lo_trinh.py`)

- **`insert_stop(route, pos, name)`**: Kiểm tra `1 <= pos <= n + 1` và `check_name(name)`. Mở rộng thêm 1 ô ở cuối (`route.append("")`), duyệt ngược `idx` từ `n` xuống `pos` để gán `route[idx] = route[idx - 1]` (đi từ cuối về trước để tránh ghi đè mất phần tử kế tiếp), đếm số bước dịch, rồi gán `route[pos - 1] = clean_name`.
- **`remove_stop(route, pos)`**: Kiểm tra `1 <= pos <= n`, lưu `removed_name = route[pos - 1]`, duyệt xuôi `idx` từ `pos - 1` đến `n - 2` để gán `route[idx] = route[idx + 1]` (đi từ trước ra sau để tránh ghi đè mất phần tử phía sau), đếm số bước dịch, rồi gọi `route.pop()` bỏ ô thừa ở cuối.
- **`reverse_range(route, i, j)`**: Dùng `left = i`, `right = j`. Chừng nào `left < right`, đổi chỗ `route[left]` và `route[right]`, tăng `left`, giảm `right`, tăng `swap_count`.
- **`reverse_route(route)`**: Gọi `reverse_range(route, 0, len(route) - 1)`.
- **`rotate_route(route, k)`**: Kiểm tra `1 <= k <= n`. Đặt `split = k - 1`; nếu `split == 0` trả về `0`. Ngược lại gọi lần lượt `reverse_range(route, 0, split - 1)`, `reverse_range(route, split, n - 1)`, `reverse_range(route, 0, n - 1)` và trả về tổng số lần đổi chỗ.

## 3. Số điểm phải dịch

Xét lộ trình đang có $n$ điểm dừng ($n \ge 1$). Vị trí chèn hợp lệ là `pos` $\in [1, n + 1]$; vị trí xóa hợp lệ là `pos` $\in [1, n]$.

| Thao tác | Vị trí 1 (đầu) | Giữa (vị trí $p \approx \lfloor n/2 \rfloor + 1$) | Cuối (`n + 1` khi chèn, `n` khi xóa) | Big-O |
|---|---|---|---|---|
| **Chèn** (`insert_stop`) | $n$ điểm (dịch toàn bộ sang phải) | $n - p + 1 \approx \lfloor n / 2 \rfloor$ điểm | $0$ điểm (chỉ nối thêm ở cuối) | $O(n)$ (tốt nhất $O(1)$ ở cuối, trung bình và xấu nhất $O(n)$) |
| **Xóa** (`remove_stop`) | $n - 1$ điểm (dịch toàn bộ phần còn lại sang trái) | $n - p \approx \lfloor n / 2 \rfloor$ điểm | $0$ điểm (chỉ gọi `pop()` bỏ ô cuối) | $O(n)$ (tốt nhất $O(1)$ ở cuối, trung bình và xấu nhất $O(n)$) |

## 4. Xoay bằng ba lần đảo

Chạy tay `rotate_route(route, k=3)` trên 5 điểm mẫu ban đầu (`n = 5`, `split_idx = k - 1 = 2`):
`["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]`

| Bước | Lộ trình sau bước |
|---|---|
| Ban đầu | `["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]` |
| Đảo đoạn đầu (`0..1`, 1 lần đổi chỗ) | `["Chợ Bến Thành", "Kho Quận 1", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]` |
| Đảo đoạn sau (`2..4`, 1 lần đổi chỗ) | `["Chợ Bến Thành", "Kho Quận 1", "Thảo Điền", "Landmark 81", "Nhà thờ Đức Bà"]` |
| Đảo cả list (`0..4`, 2 lần đổi chỗ) | `["Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền", "Kho Quận 1", "Chợ Bến Thành"]` |

### Vì sao ba lần đảo cho đúng kết quả?

Gọi lộ trình ban đầu là $A \cdot B$, trong đó $A$ là đoạn gồm $d = k - 1$ điểm đầu (`route[0..d-1]`) và $B$ là đoạn gồm $n - d$ điểm sau (`route[d..n-1]`). Mục tiêu của phép xoay bắt đầu từ điểm thứ $k$ là chuyển $A \cdot B$ thành $B \cdot A$ (giữ nguyên thứ tự nội bộ của cả $B$ lẫn $A$).

Ký hiệu $X^R$ là dãy đảo ngược của $X$:
1. Đảo đoạn đầu $A$: $A \cdot B \rightarrow A^R \cdot B$
2. Đảo đoạn sau $B$: $A^R \cdot B \rightarrow A^R \cdot B^R$
3. Đảo cả danh sách: $(A^R \cdot B^R)^R = (B^R)^R \cdot (A^R)^R = B \cdot A$

Nhờ tính chất đảo ngược hai lần triệt tiêu nhau ($(X^R)^R = X$) và đảo tích làm đảo thứ tự hai khối, kết quả luôn chính xác là $B \cdot A$.

### Số lần đổi chỗ, bộ nhớ phụ:

- **Số lần đổi chỗ theo $n$**: Đặt $d = k - 1$.
  - Khi $k = 1$ ($d = 0$): $0$ lần đổi chỗ (lộ trình giữ nguyên).
  - Khi $2 \le k \le n$: tổng số lần đổi chỗ là
    $$\left\lfloor \frac{d}{2} \right\rfloor + \left\lfloor \frac{n - d}{2} \right\rfloor + \left\lfloor \frac{n}{2} \right\rfloor \le n$$
    - Với 5 điểm mẫu và $k = 3$: $1 + 1 + 2 = 4$ lần đổi chỗ.
    - Với $n = 200.000$ và $k = 100.001$: $50.000 + 50.000 + 100.000 = 200.000$ lần đổi chỗ.
    - Độ phức tạp thời gian: $O(n)$ (chạy 200.000 điểm trong vài chục mili-giây, đạt yêu cầu dưới 2 giây).
- **Bộ nhớ phụ so với cách cắt lát**:
  - **Ba lần đảo tại chỗ**: chỉ dùng vài biến chỉ số nguyên (`left_idx`, `right_idx`, `swap_count`) và đổi chỗ trực tiếp trên `route` nên bộ nhớ phụ là **$O(1)$**, không cấp phát list mới.
  - **Cách cắt lát (`route[k-1:] + route[:k-1]`)**: tạo ra 2 list cắt đoạn rồi ghép thành list thứ 3 có $n$ phần tử, tốn bộ nhớ phụ **$O(n)$** (gấp nhiều lần kích thước mảng khi lộ trình có hàng trăm nghìn điểm dừng).
