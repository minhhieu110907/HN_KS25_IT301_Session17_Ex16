# Đề xuất và phân tích giải pháp: đối soát giỏ hàng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `same_items_v1(cart_a, cart_b)` | `cart_a`, `cart_b`: `list[str]`. | `True` nếu hai giỏ có đúng các món với đúng số lần như nhau (không xét thứ tự), ngược lại `False`. | - Bẫy 1 (khác thứ tự): `True`.<br>- Bẫy 2 (cùng tập mã, khác số lần): `False`.<br>- Bẫy 3 (rỗng / khác độ dài): `([], [])` $\rightarrow$ `True`; khác độ dài $\rightarrow$ `False`.<br>- Bẫy 4: không làm đổi `cart_a`, `cart_b`. |
| `same_items_v2(cart_a, cart_b)` | `cart_a`, `cart_b`: `list[str]`. | Cùng kết quả với `same_items_v1`. | Xử lý hệt `same_items_v1` ở mọi bẫy. |
| `compare_carts(cart_a, cart_b)` | `cart_a`, `cart_b`: `list[str]`. | `"Khớp <n> món"` hoặc `"Lệch món: cần đồng bộ lại"`. | - Bẫy 3 (hai giỏ rỗng): `"Khớp 0 món"`.<br>- Khác độ dài: `"Lệch số món: ứng dụng <a>, web <b>"`.<br>- Bẫy 5 (3.000 món gần xếp, gọi 20 lần): xong < 1 giây. |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước, lưu đồ

- **Ý tưởng**: Nếu hai giỏ khác độ dài thì trả `False` ngay. Ngược lại, sao chép hai giỏ sang `copy_a`, `copy_b`, sắp xếp tăng dần từng bản sao bằng **Insertion sort**, rồi duyệt song song so sánh từng cặp `copy_a[i] == copy_b[i]`.
- **Minh họa** (`app = ["SKU203", "SKU101", "SKU101", "SKU450", "SKU377"]`, `web = ["SKU101", "SKU377", "SKU203", "SKU450", "SKU101"]`):
  - Xếp `copy_a` $\rightarrow$ `["SKU101", "SKU101", "SKU203", "SKU377", "SKU450"]`.
  - Xếp `copy_b` $\rightarrow$ `["SKU101", "SKU101", "SKU203", "SKU377", "SKU450"]`.
  - So sánh từng vị trí `0..4`: khớp hết $\rightarrow$ `True`.
- **Giải thuật từng bước**:
  - **B1**: Nếu `len(cart_a) != len(cart_b)`, trả `False`.
  - **B2**: Tạo `copy_a = cart_a[:]` và `copy_b = cart_b[:]`.
  - **B3**: Chạy `_insertion_sort(copy_a)` và `_insertion_sort(copy_b)`.
  - **B4**: Duyệt `i` từ `0` đến `len(copy_a) - 1`: nếu `copy_a[i] != copy_b[i]` trả `False`.
  - **B5**: Trả `True`.

```mermaid
flowchart TD
    A["B1: len(a) == len(b)?"] -- Sai --> F1["Trả False"]
    A -- Đúng --> B["B2: Sao chép copy_a, copy_b"]
    B --> C["B3: Insertion sort copy_a và copy_b"]
    C --> D["B4: So sánh từng cặp copy_a[i] == copy_b[i]"]
    D -- Có lệch --> F1
    D -- Khớp hết --> T1["Trả True"]
```

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước, lưu đồ

- **Ý tưởng**: Nếu hai giỏ khác độ dài trả `False`. Ngược lại, tạo mảng đánh dấu `used = [False] * len(cart_b)`. Với mỗi món `item` trong `cart_a`, tìm tuyến tính trong `cart_b` một món bằng `item` mà chưa đánh dấu (`not used[j]`); nếu thấy thì đánh dấu `used[j] = True`, không thấy thì trả `False`.
- **Minh họa** (trên cặp giỏ mẫu):
  - `SKU203` khớp vị trí 2 của `web` (`used[2] = True`); `SKU101` (lần 1) khớp vị trí 0 (`used[0] = True`); `SKU101` (lần 2) khớp vị trí 4 (`used[4] = True`); `SKU450` khớp vị trí 3; `SKU377` khớp vị trí 1 $\rightarrow$ mọi món đều ghép được $\rightarrow$ `True`.
- **Giải thuật từng bước**:
  - **B1**: Nếu `len(cart_a) != len(cart_b)`, trả `False`.
  - **B2**: Khởi tạo `used = [False] * len(cart_b)`.
  - **B3**: Với mỗi `item` trong `cart_a`: đặt `matched = False`; duyệt `j` từ `0` đến `len(cart_b) - 1`: nếu `not used[j]` và `cart_b[j] == item` thì đặt `used[j] = True`, `matched = True`, `break`.
  - **B4**: Nếu `not matched`, trả `False`.
  - **B5**: Kết thúc vòng lặp trả `True`.

```mermaid
flowchart TD
    A["B1: len(a) == len(b)?"] -- Sai --> F1["Trả False"]
    A -- Đúng --> B["B2: Tạo used = [False]*n"]
    B --> C["B3: Duyệt từng item trong cart_a"]
    C --> D["Tìm j chưa used có cart_b[j] == item"]
    D -- Không thấy --> F1
    D -- Thấy --> E["Đánh dấu used[j] = True"]
    E --> C
    C -- Hết cart_a --> T1["Trả True"]
```

## 4. Số phép so sánh và số đo

Đo trên Python 3.14.2 (AMD64, Windows) bằng `timeit` (trung bình 3 lần) và biến đếm số phép so sánh phần tử (hạt giống xáo trộn `16`):

| Loại giỏ | n | Giải pháp 1 (`same_items_v1`) | Giải pháp 2 (`same_items_v2`) |
|---|---|---|---|
| Gần xếp theo mã | 500 | 0.08 ms (1.499 phép) | 1.65 ms (501 phép, nhưng quét $\sim n^2/2$ lần `used[j]`) |
| Gần xếp theo mã | 1.000 | 0.27 ms (2.999 phép) | 8.81 ms (1.001 phép) |
| Gần xếp theo mã | 2.000 | 0.31 ms (5.999 phép) | 40.85 ms (2.001 phép) |
| Xáo trộn (`seed=16`) | 500 | 3.65 ms (64.766 phép) | 3.44 ms (63.776 phép) |
| Xáo trộn (`seed=16`) | 1.000 | 17.42 ms (258.036 phép) | 12.14 ms (256.046 phép) |
| Xáo trộn (`seed=16`) | 2.000 | 77.16 ms (1.020.050 phép) | 55.46 ms (1.016.062 phép) |

Phiên bản Python, máy đo: Python 3.14.2 (AMD64, Windows).

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 (`Insertion sort`) | Giải pháp 2 (`Đánh dấu used`) |
|---|---|---|
| Thời gian (Big-O) | Tốt nhất $O(n)$ (gần xếp), xấu nhất $O(n^2)$. | Luôn $O(n^2)$ khi các món phần lớn khác nhau (phải quét qua các cờ `used[j]`). |
| Bộ nhớ phụ (Big-O) | $O(n)$ (2 bản sao `copy_a`, `copy_b`). | $O(n)$ (1 mảng `used` gồm $n$ giá trị `bool`). |
| Kết quả đo | Cực nhanh trên giỏ gần xếp: `2.000` món chỉ **0.31 ms** (nhanh hơn GP2 **130 lần**). | Chậm trên giỏ gần xếp: `2.000` món mất **40.85 ms**; trên giỏ xáo trộn nhỉnh hơn GP1 một chút (`55.46 ms` vs `77.16 ms`). |
| Dễ đọc, dễ bảo trì | Rất rõ ràng, tách riêng được hàm `_insertion_sort`. | Rất ngắn gọn, dễ hiểu. |
| Phù hợp bối cảnh | **Rất phù hợp**: tận dụng đặc điểm kho đã gom món gần xếp theo mã. | **Không phù hợp**: không tận dụng được thứ tự có sẵn, không qua được Bẫy 5. |

## 6. Lựa chọn và lý do

- **Chọn Giải pháp 1 (`same_items_v1`)** cho `compare_carts`. Vì trong bối cảnh Lazada phần lớn giỏ sỉ đã gần như xếp theo mã, Insertion sort đạt độ phức tạp tuyến tính $O(n)$ (chỉ `0.31 ms` cho 2.000 món), giúp 20 lần đối soát 3.000 món hoàn thành trong vài chục mili-giây (đạt Bẫy 5).
- **Nếu giỏ luôn xáo trộn, lựa chọn có đổi không?** **Có**: nếu giỏ luôn xáo trộn ngẫu nhiên thì cả hai giải pháp đều $O(n^2)$, nhưng Giải pháp 2 (`used`) tốn ít bộ nhớ hơn (chỉ 1 mảng `bool`, không phải sao chép 2 list chuỗi), chạy nhanh hơn nhẹ (`55.46 ms` vs `77.16 ms` ở $n=2000$) và có thể dừng sớm ngay khi gặp món đầu tiên không khớp.

## 7. Chạy tay

Trên cặp giỏ dòng thứ hai của kịch bản: `cart_a = ["SKU101", "SKU101", "SKU203"]`, `cart_b = ["SKU101", "SKU203", "SKU203"]`:

| Bước | Giải pháp 1 (`Insertion sort` + so sánh) | Giải pháp 2 (`used = [False, False, False]`) |
|---|---|---|
| 1 | `copy_a` đã xếp sẵn: `["SKU101", "SKU101", "SKU203"]` (2 phép so sánh: `101>=101`, `203>=101`). | `item = "SKU101"` (lần 1): gặp ở `j=0` $\rightarrow$ `used = [True, False, False]` (1 phép so sánh). |
| 2 | `copy_b` đã xếp sẵn: `["SKU101", "SKU203", "SKU203"]` (2 phép so sánh: `203>=101`, `203>=203`). | `item = "SKU101"` (lần 2): kiểm tra `j=1` (`SKU203 != SKU101`), `j=2` (`SKU203 != SKU101`) $\rightarrow$ không khớp, dừng ngay trả `False` (2 phép so sánh). |
| 3 | So sánh `i=0`: `SKU101 == SKU101` (1 phép); `i=1`: `SKU101 != SKU203` (1 phép) $\rightarrow$ dừng, trả `False`. | — |

Số phép so sánh tới khi có kết quả: giải pháp 1 tốn **6 phép so sánh**, giải pháp 2 tốn **3 phép so sánh**.
