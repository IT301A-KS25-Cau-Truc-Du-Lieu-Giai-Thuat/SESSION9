
# PHÂN TÍCH BÀI TẬP TIKI ORDER NOTICES CLI

## 1. Mục tiêu

Xây dựng chương trình quản lý thông báo đơn hàng Tiki bằng
danh sách liên kết đơn và so sánh hiệu năng với Python list.

## 2. Input / Output

### Chức năng 1: Xem k thông báo mới nhất

- Input: Số nguyên dương k.
- Output: Danh sách tối đa k thông báo mới nhất.
- Nếu k lớn hơn size: Trả về toàn bộ thông báo.
- Nếu danh sách rỗng: Trả về list rỗng.
- Nếu k không hợp lệ: Báo lỗi số thông báo phải là số nguyên dương.

### Chức năng 2: Thêm thông báo

- Input: Nội dung thông báo.
- Xử lý: Xóa khoảng trắng đầu và cuối.
- Điều kiện: Nội dung từ 1 đến 60 ký tự.
- Output: Nội dung đã thêm và số lượng thông báo mới.
- Nếu sai: Báo lỗi thông báo phải có từ 1 đến 60 ký tự.

### Chức năng 3: Xem thông báo theo thứ tự

- Input: Số thứ tự i.
- Output: Nội dung thông báo tại vị trí i.
- Thứ tự 1 là head.
- Thứ tự size là thông báo cũ nhất.
- Nếu ngoài phạm vi: Báo lỗi thứ tự phải từ 1 đến size.

### Chức năng 4: Đo hiệu năng

- Input: Các giá trị n theo đề bài.
- Output: Thời gian thực hiện bằng list và linked list.
- Dữ liệu đọc được dựng trước khi đo.
- Chỉ tính thời gian thực hiện thao tác cần so sánh.

### Chức năng 5: Thoát

- Input: Lựa chọn 5.
- Output: Cảm ơn bạn đã mua sắm trên Tiki!

## 3. Luồng chương trình

1. Khởi tạo bảng thông báo bằng make_feed().
2. Hiển thị menu chính.
3. Người dùng chọn chức năng.
4. Kiểm tra dữ liệu đầu vào.
5. Gọi hàm nghiệp vụ tương ứng.
6. Nếu dữ liệu sai, hiển thị lỗi và quay lại menu.
7. Nếu chọn thoát, kết thúc chương trình.

## 4. Phân tích Big-O

| Thao tác | Python list | Linked list |
|---|---|---|
| Thêm đầu | O(n) | O(1) |
| Đọc vị trí i | O(1) | O(n) |
| Xem k phần tử đầu | O(k) | O(k) |

### Giải thích

Thêm đầu bằng list phải dịch chuyển các phần tử cũ sang
phải để tạo vị trí mới ở đầu.

Danh sách liên kết chỉ cần tạo node mới, cho node mới trỏ
đến head cũ rồi cập nhật head.

Đọc vị trí i bằng list truy cập trực tiếp qua chỉ số.
Danh sách liên kết phải duyệt lần lượt từ head qua các node.

## 5. Kết quả đo thực nghiệm

Ghi lại kết quả chạy trên máy tính của mình.

### Thêm vào đầu

| n | list (ms) | linked list (ms) |
|---|---:|---:|
| 10000 | ... | ... |
| 20000 | ... | ... |
| 40000 | ... | ... |

### Đọc theo vị trí

| n | list (ms) | linked list (ms) |
|---|---:|---:|
| 2000 | ... | ... |
| 4000 | ... | ... |
| 8000 | ... | ... |

### Nhận xét

Khi n tăng gấp đôi, thời gian thêm đầu bằng list có xu hướng
tăng khoảng 4 lần do độ phức tạp O(n) cho mỗi lần thêm,
tổng cộng O(n²).

Danh sách liên kết có độ phức tạp O(1) cho mỗi lần thêm,
tổng cộng O(n), do đó thời gian có xu hướng tăng khoảng 2 lần.

Đối với thao tác đọc vị trí, list có độ phức tạp O(1)
cho mỗi lần đọc. Danh sách liên kết có độ phức tạp O(n)
cho mỗi lần đọc.

## 6. Kết luận

Danh sách liên kết phù hợp với màn hình thông báo Tiki
khi người dùng thường xuyên nhận thông báo mới và thêm
thông báo vào đầu danh sách.

Python list phù hợp với chức năng truy cập trực tiếp
theo vị trí vì có thể lấy phần tử bằng chỉ số nhanh chóng.

Nếu hệ thống cần cả hai thao tác với tần suất cao,
cần cân nhắc cấu trúc dữ liệu phù hợp hoặc kết hợp thêm
cơ chế truy cập khác.
