# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | Chọn cách xem "1" hoặc "2"; cách 2 nhập k (nguyên dương) | Cách 1: đánh số từng voucher kèm tổng. Cách 2: in k voucher cuối, mới nhất trước | Lô trống ở cách 1: "Lô voucher đang trống." k sai: "Lỗi: Số voucher phải là số nguyên dương". Chọn khác 1, 2: "Lựa chọn không hợp lệ." |
| 2 | Mã voucher (chuỗi), giá trị (số) | "Đã phát LZ8K2Q1A trị giá 50k. Lô có 8 voucher." | Mã không đủ 8 ký tự chữ/số hoặc không bắt đầu LZ: "Lỗi: Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ". Giá trị ngoài 10/20/50/100 hoặc không phải số: "Lỗi: Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)" |
| 3 | Chọn giải pháp "1" hoặc "2" | "Mã trùng: LZ8K2Q1A (3 lần), LZ3A9K2X (2 lần)" theo thứ tự mã tăng dần; không có: "Không có mã trùng." | Chọn khác 1, 2: "Lựa chọn không hợp lệ." |
| 4 | Không nhập gì | Bảng "n \| giải pháp 1 (ms) \| giải pháp 2 (ms)" | Không có bẫy |
| Menu chính | Một dòng chữ | Chọn 1-5, quay lại menu sau mỗi chức năng; 5 thoát | Ngoài 1-5: "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." |

## 2. Luồng chương trình

1. vouchers = make_vouchers().
2. Vòng lặp do-while mô phỏng bằng while True (điều kiện thoát đặt cuối thân lặp): in menu, đọc chọn, phân nhánh bằng match/case (switch-case).
3. case "1": submenu xem bằng match/case: liệt kê cả lô có đánh số kèm tổng, hoặc đọc k in k voucher cuối ngược thứ tự.
4. case "2": đọc mã và giá trị, gọi issue trong try/except; lỗi in "Lỗi: ..." và lô giữ nguyên, hợp lệ thì thêm vào cuối lô.
5. case "3": submenu chọn giải pháp 1 hoặc 2 bằng match/case, gọi find_duplicates_v1/v2, in danh sách mã trùng.
6. case "4": in bảng benchmark(SIZES).
7. case "5": in lời chào tạm biệt; cuối thân lặp gặp "5" thì break. case _: in cảnh báo, lặp lại.

## 3. Hai giải pháp tìm mã trùng

### Giải pháp 1

Với từng voucher, quét lại cả lô để đếm số lần mã đó xuất hiện; đếm được từ 2 lần và chưa ghi vào kết quả thì thêm (mã, số lần). Cuối cùng sort kết quả theo mã.

Ví dụ với lô 7 voucher: lấy LZ8K2Q1A ra, quét 7 phần tử, đếm 3 lần, ghi (LZ8K2Q1A, 3). Sang voucher thứ 2 cũng mã đó, quét tiếp 7 phần tử, thấy trùng nhưng đã ghi rồi nên bỏ qua.

Mã giả:

for v in vouchers:
    times = đếm other[0] == v[0] trên cả lô
    if times >= 2 và (v[0], times) chưa có trong result: thêm vào result
sort result theo mã

### Giải pháp 2

Lấy riêng mảng mã, sort để các mã trùng xếp cạnh nhau thành từng cụm. Duyệt một lượt, dùng biến đếm độ dài cụm: khi mã đổi hoặc hết list, nếu cụm dài từ 2 thì ghi (mã, độ dài). Kết quả đã theo thứ tự mã tăng dần nên không cần sort lại.

Mã giả:

codes = [mã của từng voucher]; sort(codes)
duyệt codes đếm độ dài cụm mã giống nhau; cụm >= 2 thì thêm (mã, độ dài)

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n²) vì mỗi voucher quét lại cả lô; 4.000 voucher mất 561,7 ms | O(n log n) cho việc sort rồi duyệt một lượt; 4.000 voucher mất 0,3 ms |
| Bộ nhớ phụ | O(k) với k mã trùng | O(n) cho mảng mã tạm |
| Độ dễ đọc | Dễ, quét đếm trực tiếp | Khá, cần hiểu ý tưởng cụm sau sort |
| Dễ bảo trì | Dễ, mỗi voucher tự xử lý độc lập | Dễ, tách rõ sort và đếm cụm |
| Phù hợp lô 200.000 mã | Không, cỡ 4×10¹⁰ phép so sánh | Có, đo thực tế 49,7 ms |

Phiên bản Python, máy đo: Python 3.14, laptop i5-13420H.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 34,9 | 0,1 |
| 2.000 | 138,9 (x4,0) | 0,2 (x1,7) |
| 4.000 | 561,7 (x4,0) | 0,3 (x1,5) |

Lựa chọn và lý do: chọn giải pháp 2. n gấp đôi thì giải pháp 1 lâu gấp bốn (đúng O(n²)), còn giải pháp 2 gần như không đổi trên thang này; với lô 200.000 mã giải pháp 1 cần hàng chục phút còn giải pháp 2 chỉ 0,05 giây. Bộ nhớ phụ thêm một mảng mã (200.000 tham chiếu) là chấp nhận được.
