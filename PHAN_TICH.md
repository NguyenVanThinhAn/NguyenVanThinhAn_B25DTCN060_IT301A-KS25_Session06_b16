# Phân tích và thiết kế: xoay vòng lượt ưu tiên

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `rotate_v1(drivers, k)` | `drivers` (`list[str]`), `k` (`int`) | List mới đã xoay trái `k` bước (không sửa `drivers`) | `drivers = []` → `[]`; `k = 0` hoặc `k = n` → bản sao giữ nguyên thứ tự; `k > n` → tương đương `k % n`; `k < 0` → xoay phải `-k` bước |
| `rotate_v2(drivers, k)` | `drivers` (`list[str]`), `k` (`int`) | Giống hệt `rotate_v1` | Giống `rotate_v1` trên mọi bẫy (`[]`, `k = 0`, `k > n`, `k < 0`) |
| `next_round_message(drivers, k)` | `drivers` (`list[str]`), `k` (`int`) | `Sau <k> lượt, tài xế ưu tiên: <đầu>, tiếp theo: <người 2>, <người 3>` | `drivers = []` → `Chưa có tài xế nào trong hàng.`; hàng 1 người → `Sau <k> lượt, tài xế ưu tiên: <đầu>, tiếp theo: ` |

## 2. Giải pháp 1 (Cắt lát list với chia lấy dư)

Ý tưởng: Kiểm tra hàng rỗng, chuẩn hóa dấu của `k` rồi tính `k_quantity = k % len(drivers)` để đưa số bước về `[0, n - 1]`. Sau đó cắt `drivers` thành hai phần tại điểm cắt (`k_quantity` nếu `k >= 0`, hoặc `-k_quantity` nếu `k < 0`) và nối lại bằng `+` thành list mới.

Minh họa trên ví dụ ở mục 1 (`drivers = ["An", "Bình", "Chi", "Dũng", "Em"]`, `k = 2`):
- `k_quantity = 2 % 5 = 2`.
- `drivers[2:]` là `["Chi", "Dũng", "Em"]`, `drivers[0:2]` là `["An", "Bình"]`.
- Ghép lại thành `["Chi", "Dũng", "Em", "An", "Bình"]`.

Mã giả:
```text
nếu drivers rỗng: trả về []
lưu dấu isMinus nếu k < 0 và lấy |k|
k_quantity = k % len(drivers)
nếu không âm: trả về drivers[k_quantity:] + drivers[0:k_quantity]
ngược lại: trả về drivers[-k_quantity:] + drivers[0:-k_quantity]
```

## 3. Giải pháp 2 (Xoay từng bước một bằng `pop(0)` / `append`)

Ý tưởng: Tạo bản sao `result = drivers[:]` để không sửa list gốc. Nếu `k >= 0`, lặp `k` lần thao tác lấy phần tử đầu `result.pop(0)` và đưa xuống cuối `result.append(...)`; nếu `k < 0`, lặp `-k` lần thao tác lấy phần tử cuối `result.pop()` và chèn lên đầu `result.insert(0, ...)`.

Minh họa trên ví dụ ở mục 1 (`drivers = ["An", "Bình", "Chi", "Dũng", "Em"]`, `k = 2`):
- Lượt 1: lấy `"An"` đưa xuống cuối → `["Bình", "Chi", "Dũng", "Em", "An"]`.
- Lượt 2: lấy `"Bình"` đưa xuống cuối → `["Chi", "Dũng", "Em", "An", "Bình"]`.

Mã giả:
```text
nếu drivers rỗng: trả về []
lưu dấu isMinus nếu k < 0 và lấy |k|
new_list = drivers[:]
nếu không âm:
    lặp k lần: new_list.append(new_list.pop(0))
ngược lại:
    lặp k lần: new_list.insert(0, new_list.pop())
trả về new_list
```

## 4. Đo thời gian và số thao tác

Đo với `k = n - 1`:

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| `n = 10.000` | `0.000037` | `0.017317` | 10.000 | 99.980.001 |
| `n = 20.000` | `0.000070` | `0.088475` | 20.000 | 399.960.001 |
| `n = 40.000` | `0.000144` | `0.353442` | 40.000 | 1.599.920.001 |

Phiên bản Python và máy đo: Python `3.14.5`, macOS (`Darwin x86_64`).

## 5. So sánh

| Tiêu chí | Giải pháp 1 (Cắt lát + `%`) | Giải pháp 2 (`pop(0)` + `append` từng bước) |
|---|---|---|
| Thời gian (Big-O) | $O(n)$ | $O(\|k\| \cdot n)$ (khi $k \approx n$ là $O(n^2)$) |
| Bộ nhớ phụ (Big-O) | $O(n)$ | $O(n)$ |
| Kết quả đo | Cực nhanh (`0.000144s` với `n = 40.000`, dưới `1ms` với `100.000`) | Chậm theo bậc hai (`n` gấp đôi thì thời gian tăng ~4 lần) |
| Dễ đọc, dễ bảo trì | Ngắn gọn, trực tiếp | Dễ hiểu theo mô phỏng từng lượt nhưng chậm |
| Phù hợp với bối cảnh | Rất phù hợp (đáp ứng `< 1s` với `100.000` tài xế và `99.999` lượt) | Không phù hợp với dữ liệu lớn |

Giải pháp được chọn và lý do: Chọn **Giải pháp 1 (`rotate_v1`)** cho `next_round_message`, vì chỉ tốn $O(n)$ thời gian (số thao tác tăng tuyến tính theo `n`), không phụ thuộc vào độ lớn của `k`, đáp ứng dễ dàng yêu cầu `< 1 giây` cho `100.000` tài xế với `99.999` lượt.

## 6. Chạy tay

Chạy tay hàng 5 tài xế `["An", "Bình", "Chi", "Dũng", "Em"]` với `k = 7`:

| Bước | Giải pháp 1 (`k_quantity = 7 % 5 = 2`) | Giải pháp 2 (`pop(0)` + `append` 7 lần) |
|---|---|---|
| 1 | Cắt `drivers[2:]` = `["Chi", "Dũng", "Em"]` (chép 3 tham chiếu) | `["Bình", "Chi", "Dũng", "Em", "An"]` (dịch 4 tham chiếu) |
| 2 | Cắt `drivers[0:2]` = `["An", "Bình"]` (chép 2 tham chiếu) | `["Chi", "Dũng", "Em", "An", "Bình"]` (dịch 4 tham chiếu) |
| 3 | Nối 2 lát cắt → `["Chi", "Dũng", "Em", "An", "Bình"]` (chép 5 tham chiếu) | `["Dũng", "Em", "An", "Bình", "Chi"]` (dịch 4 tham chiếu) |
| 4 | — | `["Em", "An", "Bình", "Chi", "Dũng"]` (dịch 4 tham chiếu) |
| 5 | — | `["An", "Bình", "Chi", "Dũng", "Em"]` (dịch 4 tham chiếu) |
| 6 | — | `["Bình", "Chi", "Dũng", "Em", "An"]` (dịch 4 tham chiếu) |
| 7 | — | `["Chi", "Dũng", "Em", "An", "Bình"]` (dịch 4 tham chiếu) |

Số tham chiếu phải dịch: giải pháp 1 chép `5` tham chiếu (kể cả tạo 2 lát cắt trung gian là `5 + 5 = 10` lần chép), giải pháp 2 dịch `7 * 4 = 28` tham chiếu (cộng `5` tham chiếu khi sao chép list ban đầu là `33` lần).
