"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity."""

import re


SAMPLE = [
    ["PC1001", "MOI", 120000],
    ["PC1002", "HUY", 45000],
    ["PC1003", "MOI", 89000],
    ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1006", "MOI", 310000],
]


def make_orders():
    """Trả về bản sao danh sách đơn mẫu."""
    return [order[:] for order in SAMPLE]


def money(amount):
    """Định dạng số tiền với dấu chấm phân tách hàng nghìn."""
    return f"{amount:,}".replace(",", ".") + "đ"


def _normalized_code(code):
    """Chuẩn hóa mã đơn và kiểm tra mẫu PC cùng bốn chữ số."""
    normalized = str(code).strip().upper()
    if re.fullmatch(r"PC\d{4}", normalized) is None:
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")
    return normalized


def _positive_amount(amount_text):
    """Đổi số tiền sang số nguyên dương."""
    try:
        amount = int(amount_text)
    except (TypeError, ValueError):
        raise ValueError("Số tiền phải là số nguyên dương")
    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    return amount


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái MOI vào cuối danh sách."""
    normalized_code = _normalized_code(code)
    amount = _positive_amount(amount_text)
    order = [normalized_code, "MOI", amount]
    orders.append(order)
    return order


def cancel_order(orders, code):
    """Đổi tất cả đơn đang chờ cùng mã sang trạng thái HUY."""
    normalized_code = str(code).strip().upper()
    cancelled = 0
    for order in orders:
        if order[0].upper() == normalized_code and order[1] == "MOI":
            order[1] = "HUY"
            cancelled += 1
    if cancelled == 0:
        raise ValueError(f"Không có đơn {normalized_code} đang chờ")
    return cancelled


def compact(orders):
    """Dồn đơn MOI lên đầu, giữ thứ tự, rồi đặt các đơn HUY ở cuối."""
    cancelled_orders = []
    write = 0
    assignments = 0
    original_size = len(orders)

    # Đọc từng phần tử đúng một lần; các đơn MOI được nén ổn định về đầu.
    for read in range(original_size):
        order = orders[read]
        if order[1] == "MOI":
            if write != read:
                orders[write] = order
                assignments += 1
            write += 1
        else:
            cancelled_orders.append(order)

    # Khôi phục các đơn HUY đã lưu tạm vào phần đuôi của chính danh sách đó.
    for order in cancelled_orders:
        if orders[write] is not order:
            orders[write] = order
            assignments += 1
        write += 1
    return original_size - len(cancelled_orders), assignments


def drop_cancelled(orders):
    """Nén đơn MOI tại chỗ và cắt phần đuôi đúng một lần."""
    write = 0
    original_size = len(orders)
    for read in range(original_size):
        if orders[read][1] == "MOI":
            if write != read:
                orders[write] = orders[read]
            write += 1
    removed = original_size - write
    del orders[write:]
    return removed


def merge_duplicates(orders):
    """Gộp mã đơn trùng nhau liền kề, giữ đơn đầu mỗi nhóm."""
    original_size = len(orders)
    if original_size < 2:
        return 0

    write = 1
    for read in range(1, original_size):
        if orders[read][0].upper() != orders[write - 1][0].upper():
            if write != read:
                orders[write] = orders[read]
            write += 1

    removed = original_size - write
    del orders[write:]
    return removed


def reverse_in_place(orders):
    """Đảo thứ tự bằng hai chỉ số đi dần từ hai đầu vào giữa."""
    left = 0
    right = len(orders) - 1
    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1

