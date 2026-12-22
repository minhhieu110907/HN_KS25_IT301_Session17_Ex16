"""Đối soát giỏ hàng giữa ứng dụng và trang web Lazada."""


def _insertion_sort(items):
    """Sắp xếp chèn trên bản sao list items (O(n) khi gần xếp, O(n^2) khi xấu nhất)."""
    for i in range(1, len(items)):
        key = items[i]
        j = i - 1
        while j >= 0 and items[j] > key:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = key


def same_items_v1(cart_a, cart_b):
    """Giải pháp 1: True nếu hai giỏ có đúng các món như nhau (kể cả số lần), không xét thứ tự; không sửa hai giỏ.

    Ý tưởng: sao chép hai giỏ, sắp xếp bằng Insertion sort rồi so sánh từng vị trí.
    Độ phức tạp: tốt nhất O(n) (giỏ gần xếp theo mã), xấu nhất O(n^2), bộ nhớ phụ O(n).
    """
    if len(cart_a) != len(cart_b):
        return False

    copy_a = cart_a[:]
    copy_b = cart_b[:]
    _insertion_sort(copy_a)
    _insertion_sort(copy_b)

    for i in range(len(copy_a)):
        if copy_a[i] != copy_b[i]:
            return False
    return True


def same_items_v2(cart_a, cart_b):
    """Giải pháp 2: True nếu hai giỏ có đúng các món như nhau (kể cả số lần), không xét thứ tự; không sửa hai giỏ.

    Ý tưởng: dùng mảng đánh dấu used để ghép từng món trong cart_a với một món chưa dùng trong cart_b.
    Độ phức tạp: thời gian O(n^2) khi các món phần lớn khác nhau, bộ nhớ phụ O(n).
    """
    if len(cart_a) != len(cart_b):
        return False

    used = [False] * len(cart_b)
    for item in cart_a:
        matched = False
        for j in range(len(cart_b)):
            if not used[j] and cart_b[j] == item:
                used[j] = True
                matched = True
                break
        if not matched:
            return False
    return True


def compare_carts(cart_a, cart_b):
    """Dòng kết quả đối soát, dùng giải pháp đã chọn (same_items_v1 - Insertion sort).

    Độ phức tạp: O(n) trên giỏ gần xếp theo mã, xấu nhất O(n^2).
    """
    if len(cart_a) != len(cart_b):
        return f"Lệch số món: ứng dụng {len(cart_a)}, web {len(cart_b)}"
    if same_items_v1(cart_a, cart_b):
        return f"Khớp {len(cart_a)} món"
    return "Lệch món: cần đồng bộ lại"


if __name__ == "__main__":
    app = ["SKU203", "SKU101", "SKU101", "SKU450", "SKU377"]
    web = ["SKU101", "SKU377", "SKU203", "SKU450", "SKU101"]
    print(compare_carts(app, web), same_items_v1(app, web), same_items_v2(app, web))
    print(compare_carts(["SKU101", "SKU101", "SKU203"], ["SKU101", "SKU203", "SKU203"]))
    print(compare_carts(app, web[:4]))
    print(compare_carts([], []))
    print("Giỏ ứng dụng:", app)
