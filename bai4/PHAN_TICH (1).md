# Phân tích và thiết kế: báo cáo cuối ca The Coffee House

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Ghi đơn | Món, số ly dạng chuỗi | Mã mới, số ly, tên món | `Lỗi: Món phải là số từ 1 đến 5`; `Lỗi: Số ly phải là số nguyên từ 1 đến 20`; không thêm đơn sai |
| Báo cáo | Sổ đơn, top = 3 | Tổng ly, số món, món bán chạy, mã đơn mới nhất trước | Rỗng: `Ca này chưa có đơn nào.` |
| Tra cứu | Mã đơn dạng chuỗi | Mã, số ly, tên món | `Không tìm thấy đơn.`; bỏ khoảng trắng, không phân biệt hoa thường |
| Đo | n = 5000, 10000, 20000 | Thời gian hai bản và tỷ lệ tăng | Dùng dữ liệu giả lập riêng |
| Thoát | Chọn 5 | `Đã chốt ca. Hẹn gặp lại!` | Kết thúc vòng lặp |

Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

Biên của report_fast:
- Sổ rỗng trả `(0, 0, None, 0, [])`.
- top = 0 trả danh sách đơn gần nhất rỗng.
- top > n lấy toàn bộ đơn, mới nhất trước.
- Bằng số ly chọn món xuất hiện trước.
- Không sửa sổ; không dùng các thao tác bị cấm.

Luồng: tạo sổ mẫu → in menu → đọc lựa chọn → xử lý →
báo lỗi nếu có → lặp đến khi chọn 5.

## 2. Các đoạn của report_slow

Gọi n là số đơn, d là số món, t = min(top, n).

| Đoạn | Việc làm | Thao tác list | Số bước theo n, d | Big-O |
|---|---|---|---|---|
| Tìm món khác nhau | Lập danh sách món | `not in`, nối bằng `+` | Tối đa n·d lượt xét và d(d−1)/2 lượt sao chép | O(nd + d²) |
| Tìm bán chạy | Đếm ly của từng món | Duyệt sổ d lần | n·d | O(nd) |
| Tổng ly | Cộng số ly | Duyệt sổ | n | O(n) |
| Đảo mã đơn | Đưa mã vào đầu list | `insert(0, ...)` | n(n−1)/2 lượt dịch | O(n²) |
| Cắt đơn thừa | Giữ top đơn | `pop()` cuối | n−t | O(n−t) |

Khi d cố định, insert(0) là nút thắt chính vì phải dịch
O(n²) phần tử. Nếu d tăng gần n, các đoạn O(nd) cũng
có thể tốn O(n²).

## 3. Thiết kế report_fast

- Dùng hai list song song: tên món và tổng ly.
- Duyệt sổ một lần; tìm vị trí món rồi cộng số ly.
- Món mới được thêm bằng append, không nối list bằng +.
- Duyệt tổng ly từng món, chỉ cập nhật khi lớn hơn để giữ
  ưu tiên món xuất hiện trước.
- Lấy trực tiếp t mã từ cuối sổ, không đảo toàn bộ sổ.

## 4. Big-O và số đo

| Bản | Big-O thời gian | Bộ nhớ phụ, gồm kết quả |
|---|---|---|
| report_slow | O(n² + nd), tức O(n²) vì d ≤ n | O(n + d) |
| report_fast | O(nd + n + d + t); d cố định là O(n) | O(d + t) |

Bản mới vẫn có thể O(n²) nếu số món d tăng theo n.
Trong dữ liệu đề, d = 30 nên chạy tuyến tính theo n.

Phiên bản Python, máy đo: Python 3.12.16, Linux x86_64,
môi trường của trợ lý; timeit, number=1.

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 5.000 | 5.923 | 1.098 |
| 10.000 | 17.983 (x3.0) | 2.757 (x2.5) |
| 20.000 | 65.389 (x3.6) | 4.819 (x1.7) |

Bản mới đạt kiểm tra 200.000 đơn trong 2 giây.
Toàn bộ kiểm tra: 8/8 mục đạt.

## Nghiên cứu mở rộng

Cách đo thời gian đáng tin:
- perf_counter đo khoảng thời gian với độ phân giải cao.
- Tạo dữ liệu ngoài vùng đo; chạy làm nóng rồi đo nhiều lần.
- timeit.repeat(repeat=5, number=10) đo 5 lô, mỗi lô 10 lần;
  chia thời gian mỗi lô cho 10 để có thời gian mỗi lần gọi.
- Giá trị nhỏ nhất phản ánh lần ít bị tác vụ khác làm chậm;
  trung vị thể hiện mức điển hình, ít bị ảnh hưởng bởi ngoại lệ.
- timeit mặc định tạm tắt bộ gom rác trong lúc đo.

Đo report_fast trên 50.000 đơn, đơn vị ms/lần:

| Cách đo | Nhỏ nhất | Lớn nhất | Trung vị |
|---|---|---|---|
| 20 lần perf_counter | 10.616 | 15.465 | 12.222 |
| timeit.repeat, mỗi mẫu là trung bình 10 lần | 11.788 | 13.102 | 12.282 |

Giải thích: các lần đo chênh nhau do lịch CPU, tác vụ nền,
bộ nhớ đệm, thay đổi xung CPU và bộ gom rác. Vì vậy một
lần đo chưa đủ tin cậy; nên xem nhiều mẫu.

Nguồn đã đọc:
1. https://docs.python.org/3/library/time.html#time.perf_counter
2. https://docs.python.org/3/library/timeit.html#timeit.Timer.repeat