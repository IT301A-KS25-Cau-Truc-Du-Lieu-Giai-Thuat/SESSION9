
# PHÂN TÍCH VÀ THIẾT KẾ - CO.OPMART

## 1. Mục tiêu bài toán

Xây dựng chương trình quản lý hai hàng chờ thu ngân bằng
danh sách liên kết đơn.

Mỗi khách hàng có một số thứ tự tăng dần. Khi khách vào quầy,
khách được thêm vào cuối hàng chờ.

Khi đóng quầy 2, toàn bộ khách ở quầy 2 được chuyển sang
quầy 1. Kết quả phải giữ thứ tự số thứ tự tăng dần.

Hai giải pháp gộp được triển khai và đo thời gian thực tế.

## 2. Input / Output từng chức năng

### Chức năng 1: Xem hai quầy

Input:
- Không có.

Output:
- Chuỗi danh sách khách của quầy 1.
- Chuỗi danh sách khách của quầy 2.

Trường hợp đặc biệt:
- Quầy rỗng hiển thị None.

### Chức năng 2: Khách vào quầy

Input:
- Số quầy 1 hoặc 2.

Xử lý:
- Kiểm tra số quầy.
- Cấp số thứ tự tiếp theo.
- Tăng số thứ tự tiếp theo lên 1.
- Thêm khách vào cuối hàng chờ.

Output:
- Số thứ tự khách vừa nhận.
- Quầy khách vừa vào.

Trường hợp sai:
- Nhập 0, 3, chữ hoặc chuỗi rỗng.
- Báo lỗi: Quầy phải là 1 hoặc 2.
- Không thay đổi số thứ tự tiếp theo.

### Chức năng 3: Đóng quầy 2

Input:
- Không có.

Xử lý:
- Gộp hai hàng chờ theo số thứ tự tăng dần.
- Chuyển toàn bộ node từ quầy 2 sang quầy 1.
- Cập nhật head và tail.
- Đặt head và tail quầy 2 bằng None.

Output:
- Số khách đã chuyển.
- Danh sách mới của quầy 1 và quầy 2.

Trường hợp đặc biệt:
- Quầy 2 rỗng: chuyển 0 khách.
- Quầy 1 rỗng: nhận toàn bộ khách quầy 2.
- Cả hai quầy rỗng: kết quả vẫn là hai quầy rỗng.

### Chức năng 4: Phục vụ khách

Input:
- Số quầy 1 hoặc 2.

Xử lý:
- Kiểm tra số quầy.
- Lấy khách đầu hàng.
- Cập nhật head.
- Nếu quầy trở thành rỗng, cập nhật tail bằng None.

Output:
- Số thứ tự khách được phục vụ.

Trường hợp sai:
- Số quầy không hợp lệ: Quầy phải là 1 hoặc 2.
- Quầy hợp lệ nhưng không có khách:
  Quầy 1 không có khách hoặc Quầy 2 không có khách.

### Chức năng 5: Đo so sánh hai giải pháp

Input:
- Các kích thước 500, 1000, 2000.

Xử lý:
- Tạo dữ liệu hai quầy trước khi đo.
- Đo thời gian merge_v1.
- Tạo cặp dữ liệu mới.
- Đo thời gian merge_v2.

Output:
- Bảng thời gian tính bằng mili giây.

### Chức năng 6: Thoát

Input:
- Lựa chọn 6.

Output:
- Co.opmart cảm ơn quý khách!

## 3. Luồng chương trình

1. Khởi tạo Store bằng make_store().
2. Hiển thị menu chính.
3. Nhận lựa chọn từ người dùng.
4. Gọi chức năng tương ứng.
5. Nếu dữ liệu không hợp lệ, thông báo lỗi.
6. Quay lại menu chính.
7. Nếu chọn 6, kết thúc chương trình.

## 4. Hai giải pháp gộp hàng chờ

Giả sử:

Quầy 1:
101 -> 104 -> 105 -> 109

Quầy 2:
103 -> 106 -> 107 -> 108 -> 110

Kết quả:
101 -> 103 -> 104 -> 105 -> 106 -> 107
-> 108 -> 109 -> 110

### 4.1. Giải pháp 1: Chèn từng node vào đúng vị trí

Ý tưởng:

- Lấy node đầu tiên của quầy 2.
- Tìm vị trí phù hợp trong quầy 1.
- Nối node vào vị trí đó.
- Lặp lại cho đến khi quầy 2 rỗng.

Mã giả:

WHILE quầy 2 còn khách:
    Lấy node đầu quầy 2
    Tìm vị trí phù hợp trong quầy 1
    Chèn node vào vị trí đó
    Tăng số khách đã chuyển

Cập nhật tail và làm rỗng quầy 2.

Sơ đồ:

Ban đầu:

A: 101 -> 104 -> 105 -> 109
B: 103 -> 106 -> 107 -> 108 -> 110

Lấy 103:
A: 101 -> 103 -> 104 -> 105 -> 109

Lấy 106:
A: 101 -> 103 -> 104 -> 105 -> 106 -> 109

Lấy tiếp từng node cho đến khi B rỗng.

Đặc điểm:

- Không tạo node mới.
- Giữ nguyên các node cũ.
- Mỗi node của B phải tìm vị trí chèn trong A.

Phân tích số node phải đi qua:

Gọi n là số khách ở quầy 1, m là số khách ở quầy 2.

Trong trường hợp xấu nhất, mỗi node của B phải đi qua
tối đa n + m node đã được xử lý.

Số lượt duyệt có thể đạt:

O(m(n + m))

Nếu n và m cùng tăng theo một kích thước N:

O(N²)

Bộ nhớ phụ: O(1).

### 4.2. Giải pháp 2: Gộp bằng hai con trỏ

Ý tưởng:

- Dùng current_a trỏ vào đầu quầy 1.
- Dùng current_b trỏ vào đầu quầy 2.
- So sánh hai số thứ tự.
- Chọn node nhỏ hơn.
- Nối node vào cuối danh sách kết quả.
- Di chuyển con trỏ tương ứng.
- Khi một quầy hết khách, nối phần còn lại của quầy kia.

Mã giả:

current_a = a.head
current_b = b.head

WHILE cả hai quầy còn khách:
    IF current_a.value <= current_b.value:
        Chọn node current_a
        Di chuyển current_a
    ELSE:
        Chọn node current_b
        Di chuyển current_b
        Tăng số khách chuyển

    Nối node được chọn vào cuối kết quả

Nối phần còn lại của quầy 1 hoặc quầy 2.

Cập nhật head và tail quầy 1.
Đặt head và tail quầy 2 bằng None.

Sơ đồ con trỏ:

Ban đầu:

A: 101 -> 104 -> 105 -> 109
     ^
     current_a

B: 103 -> 106 -> 107 -> 108 -> 110
     ^
     current_b

So sánh 101 và 103:
Chọn 101.

So sánh 104 và 103:
Chọn 103.

So sánh 104 và 106:
Chọn 104.

Tiếp tục đến khi một quầy hết khách.

Kết quả:

101 -> 103 -> 104 -> 105 -> 106
-> 107 -> 108 -> 109 -> 110

Đặc điểm:

- Không tạo node mới.
- Không sử dụng list Python.
- Mỗi node chỉ được xử lý tối đa một lần.
- Giữ nguyên thứ tự tăng dần.

Phân tích số node phải đi qua:

Gọi n là số khách quầy 1, m là số khách quầy 2.

Mỗi vòng lặp xử lý một node.

Tối đa:
- n + m - 1 lần so sánh khi cả hai quầy đều có khách.
- Phần node còn lại được nối trực tiếp.
- Việc đếm số khách còn lại của quầy 2 cần tối đa m lần duyệt.

Tổng độ phức tạp:

O(n + m)

Bộ nhớ phụ: O(1).

## 5. So sánh hai giải pháp

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | Chậm hơn khi dữ liệu lớn | Nhanh hơn |
| Bộ nhớ phụ | O(1) | O(1) |
| Độ dễ đọc | Dễ hiểu thao tác chèn | Cần hiểu hai con trỏ |
| Dễ bảo trì | Nhiều trường hợp chèn cần xử lý | Luồng gộp rõ ràng |
| Phù hợp bối cảnh | Phù hợp dữ liệu nhỏ | Phù hợp hàng chờ lớn |

## 6. Kết quả đo thực nghiệm

Máy thử nghiệm: Ghi CPU, RAM và phiên bản Python của máy thực tế.

Kết quả chạy:

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---:|---:|
| 500 | ... | ... |
| 1000 | ... | ... |
| 2000 | ... | ... |

Nhận xét:

- Khi số khách tăng, giải pháp 1 có xu hướng tăng thời gian
nhanh hơn do phải tìm vị trí chèn cho từng node.
- Giải pháp 2 tăng gần tuyến tính theo tổng số node.
- Khi kích thước dữ liệu tăng gấp đôi, giải pháp 2
có xu hướng mất khoảng gấp đôi thời gian.
- Kết quả thực tế có thể dao động do CPU, bộ nhớ và
các tiến trình khác trên máy tính.

## 7. Kết luận

Chọn giải pháp 2 để triển khai chức năng đóng quầy.

Lý do:

- Thời gian xử lý O(n + m).
- Không cần tạo node mới.
- Không sử dụng bộ nhớ phụ tăng theo số khách.
- Giữ nguyên thứ tự số thứ tự khách.
- Phù hợp với hệ thống siêu thị có số lượng khách lớn.

Giải pháp 1 vẫn hữu ích để nghiên cứu cách chèn node
vào danh sách liên kết và so sánh hiệu năng.
