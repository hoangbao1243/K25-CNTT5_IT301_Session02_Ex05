# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | `(["KH01", "KH02", "KH01"], 2)` | `["KH01"]` | `[]` | Sai | `["KH01"]` / `["KH01"]` |
| 2 | `(["KH01", "kh01 "], 2)` | `["KH01"]` | `[]` | Sai | `["KH01"]` / `["KH01"]` |
| 3 | `(["kh01 ", "kh01 ", "kh01 "], 2)` | `["KH01"]` | `["kh01 "]` | Sai | `["KH01"]` / `["KH01"]` |
| 4 | `(["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2)` | `["KH02", "KH09"]` | `["KH09", "KH02"]` | Sai | `["KH02", "KH09"]` / `["KH02", "KH09"]` |
| 5 | `(["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2)` | `["KH01", "KH03"]` | `[]` | Sai | `["KH01", "KH03"]` / `["KH01", "KH03"]` |
| 6 | `(["KH02", "KH02", "KH02", "kh02", "kh02", "kh02"], 2)` | `["KH02"]` | `["KH02", "kh02"]` | Sai | `["KH02"]` / `["KH02"]` |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | Bộ 1, Bộ 5 | `if buyers.count(b) > min_orders ...` (dòng 10) | Đề yêu cầu "từ `min_orders` trở lên" (`>=`), AI viết `>` nên khách có đúng `min_orders` đơn bị loại. |
| 2 | Bộ 2, Bộ 3, Bộ 5, Bộ 6 | `for b in buyers:` và `buyers.count(b)` (dòng 9-10) | Không chuẩn hóa (`strip().upper()`) nên `"KH01"` và `"kh01 "` bị tính tách rời; kết quả giữ chữ thường/khoảng trắng hoặc bị lặp. |
| 3 | Bộ 4 | `return result` (dòng 12) | Thêm vào `result` theo thứ tự xuất hiện trong `buyers` mà không sắp xếp tăng dần theo mã. |

### Chạy tay lỗi 1
Thử trên `buyers = ["KH01", "KH02", "KH01"]`, `min_orders = 2`:

| Bước | `b` | `buyers.count(b)` | `> 2`? | `result` sau bước |
|---|---|---|---|---|
| 1 | `"KH01"` | 2 | Sai | `[]` |
| 2 | `"KH02"` | 1 | Sai | `[]` |
| 3 | `"KH01"` | 2 | Sai | `[]` |

Trả về `[]`, đúng ra phải là `["KH01"]`.

### Chạy tay lỗi 2
Thử trên `buyers = ["KH01", "kh01 "]`, `min_orders = 2`:

| Bước | `b` | `buyers.count(b)` | Kết quả kỳ vọng | `result` thực tế |
|---|---|---|---|---|
| 1 | `"KH01"` | 1 | Đếm chung là 2 | `[]` |
| 2 | `"kh01 "` | 1 | Thêm `"KH01"` | `[]` |

Do `"KH01" != "kh01 "` nên mỗi chuỗi chỉ đếm được 1 lần, không gộp được đơn của cùng 1 khách.

### Chạy tay lỗi 3
Thử trên `buyers = ["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"]`, `min_orders = 2`:

| Lần duyệt | `b` | `count(b) > 2`? | `b not in result`? | `result` sau bước |
|---|---|---|---|---|
| 1 | `"KH09"` | Đúng (3 > 2) | Đúng | `["KH09"]` |
| 2-3 | `"KH09"` | Đúng | Sai | `["KH09"]` |
| 4 | `"KH02"` | Đúng (3 > 2) | Đúng | `["KH09", "KH02"]` |
| 5-6 | `"KH02"` | Đúng | Sai | `["KH09", "KH02"]` |

Trả về `["KH09", "KH02"]` thay vì `["KH02", "KH09"]`.

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của `count()` với n đơn của n khách khác nhau: mỗi lần gọi `buyers.count(b)` phải duyệt hết cả `buyers` (n phép so sánh). Vòng `for` lặp n lần nên tổng cộng thực hiện `n * n = n^2` phép so sánh.

Số lần so sánh của `in result`: với `min_orders > 1` trên n khách khác nhau, vế `buyers.count(b) > min_orders` luôn sai nên Python bỏ qua `b not in result` (0 phép so sánh). Trường hợp xấu nhất khi `min_orders <= 1` (khách nào cũng đạt): `result` tăng dần từ 0 đến `n - 1` phần tử, tổng số lần so sánh là `0 + 1 + ... + (n - 1) = n(n - 1)/2`.

Big-O thời gian: `O(n^2)` ; bộ nhớ phụ: `O(n)` (vì `result` có thể chứa tối đa n mã khách, không phải `O(1)`).

Thời gian đo với 50.000 đơn (25.000 khách, mỗi khách 2 đơn): 71,22 giây (Python 3.12.10, Windows 11, CPU Intel64).

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Sửa | Cần chuẩn hóa mã sang list mới (`strip().upper()`) rồi mới duyệt để không sửa list gốc. |
| `buyers.count(b) > min_orders` | Sửa | Đổi thành `clean.count(b) >= min_orders` để không bỏ sót khách có đúng `min_orders` đơn. |
| `b not in result` và `append` | Giữ (hàm 1) / Loại bỏ (hàm 2) | Giữ ở hàm 1 để tránh thêm trùng; sang hàm 2 bỏ vì dữ liệu đã sắp xếp nên các mã giống nhau nằm cạnh nhau. |
| Giá trị trả về `result` | Sửa | Gọi `result.sort()` trước khi trả về để xếp tăng dần theo mã. |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | Không đúng sự thật; thực tế là `O(n^2)` thời gian và `O(n)` bộ nhớ phụ. |

## 5. Giải pháp thứ hai

Ý tưởng: Tạo bản sao danh sách đã chuẩn hóa (`strip().upper()`) và sắp xếp tăng dần bằng `sorted()`. Sau đó duyệt một lượt qua danh sách đã sắp xếp, đếm số đơn liên tiếp của cùng một mã; khi chuyển sang mã mới (hoặc hết danh sách), nếu số đếm `>= min_orders` thì thêm vào `result`. Vì danh sách đầu đã sắp xếp nên `result` tự động đúng thứ tự tăng dần và không bị trùng.

Mã giả:
```text
neu buyers rong: tra ve []
ds = sorted(b.strip().upper() cho moi b trong buyers)
current = ds[0], count = 1, result = []
duyet b tu phan tu thu 2 cua ds:
    neu b == current:
        count = count + 1
    nguoc lai:
        neu count >= min_orders: them current vao result
        current = b
        count = 1
neu count >= min_orders: them current vao result
tra ve result
```

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | `O(n^2)` | `O(n log n)` |
| Bộ nhớ phụ (Big-O) | `O(n)` | `O(n)` |
| Thời gian đo với 50.000 đơn | 77,01 giây | 0,02 giây |
| Dễ đọc | Ngắn, dễ đọc | Dễ đọc, rõ ràng |
| Phù hợp với 100 đơn / 50.000 đơn | 100 đơn ổn; 50.000 đơn quá chậm | Tốt cho cả 100 đơn và 50.000 đơn |

Giải pháp chọn cho báo cáo quý và lý do: Chọn giải pháp thứ hai (`loyal_customers_fast`) vì cho kết quả chính xác, chạy 50.000 đơn chỉ mất ~0,02 giây (trong khi hàm dùng `count()` mất hơn 1 phút) và vẫn không cần dùng `set` hay `dict`.
