"""Xoay vòng danh sách tài xế ưu tiên tại điểm đón sân bay của GrabCar."""


def rotate_v1(drivers, k):
    """List MỚI sau khi xoay drivers sang trái k bước (k âm: sang phải); không sửa drivers."""
    # Ý tưởng: chia lấy dư k % n để xác định điểm cắt rồi ghép 2 lát cắt list.
    # Độ phức tạp: thời gian O(n), bộ nhớ phụ O(n).
    if not drivers:
        return []

    isMinus = False
    if k < 0:
        isMinus = True
        k = k * -1

    k_quantity = k % len(drivers)
    new_list = []
    if not isMinus:
        new_list = drivers[k_quantity:] + drivers[0:k_quantity]
    else:
        new_list = drivers[-k_quantity:] + drivers[0:-k_quantity]

    return new_list


def rotate_v2(drivers, k):
    """Cùng kết quả với rotate_v1, cài theo giải pháp thứ hai."""
    # Ý tưởng: sao chép list rồi xoay từng bước một bằng pop(0)/append (k > 0) hoặc pop()/insert(0, ...) (k < 0).
    # Độ phức tạp: thời gian O(|k| * n), bộ nhớ phụ O(n).
    if not drivers:
        return []

    isMinus = False
    if k < 0:
        isMinus = True
        k = k * -1

    new_list = drivers[:]
    if not isMinus:
        for i in range(k):
            first = new_list.pop(0)
            new_list.append(first)
    else:
        for i in range(k):
            last = new_list.pop()
            new_list.insert(0, last)

    return new_list


def next_round_message(drivers, k):
    """Thông báo lượt ưu tiên sau k lượt, dùng giải pháp đã chọn."""
    # Ý tưởng: dùng rotate_v1 (O(n)) lấy thứ tự mới rồi định dạng tài xế đầu và tối đa 2 người tiếp theo.
    # Độ phức tạp: thời gian O(n), bộ nhớ phụ O(n).
    rotated = rotate_v1(drivers, k)
    if not rotated:
        return "Chưa có tài xế nào trong hàng."

    next_drivers = ", ".join(rotated[1:3])
    return f"Sau {k} lượt, tài xế ưu tiên: {rotated[0]}, tiếp theo: {next_drivers}"


if __name__ == "__main__":
    drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
    print(rotate_v2(drivers, 2))
    print(next_round_message(drivers, 2))
    print(next_round_message(drivers, 7))
    print(next_round_message(drivers, -1))
    print(next_round_message([], 3))
    fleet = [f"TX{k}" for k in range(100000)]
    print(next_round_message(fleet, 99999), "| danh sách gốc:", fleet[0])
