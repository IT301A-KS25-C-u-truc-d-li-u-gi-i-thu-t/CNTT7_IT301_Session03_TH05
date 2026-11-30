# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lượt gần nhất | Số lượt k (int) | In k lượt quẹt gần nhất, mới nhất trước | Lỗi: Số lượt phải là số nguyên dương |
| 2. Ghi lượt mới | Mã thẻ (str), giờ quẹt (str) | Thông báo ghi thành công và tổng số lượt | Mã thẻ sai, giờ sai định dạng hoặc giờ sớm hơn lượt trước |
| 3.1. Đếm lượt của một thẻ | Mã thẻ (str) | Thẻ VT1024 quẹt 3 lượt. | Mã thẻ phải gồm VT và 4 chữ số |
| 3.2. Giờ đông nhất | Không cần nhập thêm | Giờ đông nhất: 08:00-08:59 với 3 lượt. | Chưa có lượt quẹt nào nếu nhật ký rỗng |
| 4. Đo hiệu năng | Không cần nhập thêm | Bảng thời gian chạy với 20.000, 40.000 và 80.000 lượt | Không có |
| Menu chính, menu phụ | Lựa chọn (str) | Chạy chức năng được chọn | Lựa chọn không hợp lệ |

### Các trường hợp đặc biệt

- Nếu k lớn hơn số lượt hiện có thì in tất cả lượt quẹt.
- Nếu k bằng 0, số âm hoặc không phải số nguyên thì báo lỗi.
- Mã thẻ nhập chữ thường hoặc có khoảng trắng thì dùng `strip()` và `upper()` để chuẩn hóa.
- Giờ quẹt phải đúng dạng HH:MM và nằm trong khoảng 00:00 đến 23:59.
- Giờ quẹt mới không được sớm hơn lượt trước, nhưng bằng nhau thì vẫn được thêm.
- Khi nhập sai dữ liệu thì không được làm thay đổi nhật ký.
- Nếu hai khung giờ có cùng số lượt lớn nhất thì lấy giờ sớm hơn.
- Nếu nhật ký rỗng thì hàm `busiest_hour()` trả về `(None, 0)`.

## 2. Luồng chương trình

Đầu tiên chương trình gọi hàm `make_logs()` để tạo danh sách nhật ký mẫu. Sau đó dùng vòng lặp `while True` để hiển thị menu và cho người dùng chọn chức năng.

### Chức năng 1: Xem các lượt quẹt gần nhất

- Nhập số lượt k muốn xem.
- Kiểm tra k có phải số nguyên dương không.
- Dùng vòng lặp duyệt từ cuối danh sách về đầu.
- Dùng `min(k, n)` để tránh lấy quá số lượt hiện có.
- Chuyển số phút thành giờ HH:MM rồi in ra màn hình.

### Chức năng 2: Ghi lượt quẹt mới

- Nhập mã thẻ và giờ quẹt.
- Kiểm tra mã thẻ có đúng dạng VT và 4 chữ số không.
- Dùng hàm `parse_time()` để đổi giờ thành số phút.
- So sánh thời gian vừa nhập với thời gian của lượt cuối.
- Nếu hợp lệ thì dùng `append()` để thêm lượt mới vào cuối danh sách.
- Nếu không hợp lệ thì báo lỗi và quay lại menu.

### Chức năng 3: Tra cứu

**Đếm lượt của một thẻ:**

- Nhập mã thẻ cần tìm.
- Tạo biến `count = 0`.
- Duyệt qua danh sách nhật ký, nếu mã thẻ trùng thì tăng `count` lên 1.
- Trả về số lượt quẹt của thẻ.

**Tìm giờ đông nhất:**

- Tạo list `counts = [0] * 24` để đếm số lượt của từng giờ.
- Duyệt qua danh sách nhật ký.
- Lấy số phút chia nguyên cho 60 để xác định giờ.
- Tăng số lượt tại vị trí giờ tương ứng.
- Duyệt qua 24 phần tử để tìm giờ có số lượt lớn nhất.
- Dùng dấu `>` để khi hai giờ có số lượt bằng nhau thì giữ lại giờ sớm hơn.
- Trả về giờ đông nhất và số lượt của giờ đó.

### Chức năng 4: Đo hiệu năng

- Tạo dữ liệu giả lập bằng hàm `make_big_logs()` với 20.000, 40.000 và 80.000 lượt.
- Dùng `timeit` để đo thời gian chạy của hai hàm `count_card()` và `busiest_hour()`.
- Mỗi hàm chạy 10 lần rồi lấy thời gian trung bình.
- Đổi thời gian từ giây sang mili giây.
- Tính tỉ lệ tăng thời gian so với lần đo trước.
- In kết quả ra màn hình.

### Chức năng 5: Thoát

Khi người dùng chọn 5 thì chương trình in thông báo tạm biệt và dùng `break` để thoát khỏi vòng lặp.

Nếu người dùng nhập sai thì chương trình báo lỗi và hiển thị lại menu.

## 3. Big-O

Gọi n là tổng số lượt quẹt trong danh sách và k là số lượt cần xem.

| Thao tác | Thời gian | Bộ nhớ phụ | Lý do |
|---|---|---|---|
| Xem k lượt gần nhất | O(min(k, n)) | O(min(k, n)) | Chỉ duyệt và tạo list chứa số lượt cần xem |
| Ghi lượt quẹt mới | O(1) trung bình phân bổ | O(1) | Chỉ kiểm tra lượt cuối và dùng append() để thêm dữ liệu |
| Đếm lượt của một thẻ | O(n) | O(1) | Duyệt toàn bộ danh sách và chỉ dùng một biến đếm |
| Tìm giờ đông nhất | O(n) | O(1) | Duyệt toàn bộ danh sách và dùng 24 bộ đếm cố định |

### Giải thích thêm

Hàm `latest()` không cần đảo ngược toàn bộ danh sách mà chỉ lấy số lượt người dùng yêu cầu. Cách này giúp tiết kiệm bộ nhớ khi danh sách có nhiều dữ liệu.

Hàm `add_swipe()` dùng `append()` nên thời gian trung bình phân bổ là O(1). Tuy nhiên, nếu list phải mở rộng vùng nhớ thì một lần thêm có thể mất O(n).

Hàm `count_card()` phải duyệt qua tất cả lượt quẹt nên thời gian là O(n). Hàm chỉ dùng một số biến nên bộ nhớ phụ là O(1).

Hàm `busiest_hour()` có thời gian là O(n + 24). Vì 24 là hằng số nên rút gọn thành O(n). List bộ đếm luôn có 24 phần tử dù dữ liệu tăng lên nên bộ nhớ phụ là O(1).

Ở đây giả sử mã thẻ và chuỗi giờ nhập vào có độ dài giới hạn.

## 4. Số đo trên máy của bạn

- Phiên bản Python: (bổ sung sau).
- Máy đo: Laptop cá nhân, hệ điều hành Windows.
- Mỗi thao tác chạy 10 lần rồi lấy thời gian trung bình.

| n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
|---|---|---|
| 20.000 | 0.72 | 0.98 |
| 40.000 | 1.47 (x2.1) | 1.76 (x1.8) |
| 80.000 | 2.70 (x1.8) | 3.52 (x2.0) |

### Nhận xét

Sau khi chạy thử trên máy, em thấy khi số lượt quẹt tăng gấp đôi thì thời gian chạy của hai hàm cũng tăng gần gấp đôi.

Thời gian không tăng đúng 2 lần vì còn phụ thuộc vào hiệu năng máy tính và các ứng dụng đang chạy.

Kết quả đo phù hợp với độ phức tạp O(n) đã phân tích ở trên, vì cả hai hàm đều phải duyệt qua toàn bộ danh sách nhật ký.

Em sử dụng `timeit` để chạy mỗi hàm 10 lần rồi lấy thời gian trung bình, giúp kết quả đo ổn định hơn so với chỉ chạy một lần.