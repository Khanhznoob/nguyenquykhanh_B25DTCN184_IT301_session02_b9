# PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
## 1. Phân tích Input/Output

### parse_hour(text)
- Input: Chuỗi thời gian kiểu str
- Output: Giờ kiểu int nếu hợp lệ, None nếu sai định dạng hoặc ngoài phạm vi
### count_by_hour(times)
- Input: List các chuỗi thời gian
- Output: List 24 số đếm và số dòng lỗi
### peak_hour_message(times)
- Input: List các chuỗi thời gian
- Output: Chuỗi thông báo giờ cao điểm và số dòng lỗi

## 2. Thiết kế giải pháp

Sử dụng list gồm 24 ô, mỗi ô tương ứng một giờ từ 0 đến 23
Mỗi đơn hợp lệ sẽ tăng giá trị ô tương ứng, không cần lưu từng đơn
Các ô có giá trị khác 0 trong dữ liệu mẫu
- Giờ 9: 1 đơn
- Giờ 13: 1 đơn
- Giờ 20: 3 đơn
- Giờ 21: 1 đơn

## 3. Các bước kiểm tra trong parse_hour

1. Kiểm tra kiểu dữ liệu đầu vào
2. Xóa khoảng trắng hai đầu
3. Kiểm tra chuỗi có đúng 5 ký tự
4. Kiểm tra ký tự thứ 3 là dấu hai chấm
5. Kiểm tra các ký tự còn lại là chữ số
6. Chuyển giờ và phút sang số nguyên
7. Kiểm tra giờ từ 0 đến 23 và phút từ 0 đến 59
8. Hợp lệ thì trả về giờ, ngược lại trả về None

Cần kiểm tra độ dài và dấu hai chấm trước khi gọi int để tránh lỗi chuyển đổi chuỗi

## 4. Mã giả peak_hour_message

- Gọi count_by_hour để lấy danh sách đếm và số dòng lỗi
- Nếu tổng số đơn hợp lệ bằng 0 thì trả về thông báo chưa có đơn
- Khởi tạo giờ cao điểm bằng 0
- Duyệt 24 ô đếm để tìm giờ có số đơn lớn nhất
- Chỉ cập nhật khi số đơn lớn hơn giá trị hiện tại
- Trả về thông báo giờ cao điểm và số dòng lỗi
Khi hai giờ bằng nhau, chỉ cập nhật khi lớn hơn nên giờ xuất hiện trước được giữ lại

## 5. Mở rộng giờ vắng nhất
Thêm biến lưu giờ có số đơn thấp nhất trong các giờ có ít nhất một đơn
Duyệt 24 ô đếm để tìm giá trị nhỏ nhất lớn hơn 0
Độ phức tạp không thay đổi

## 6. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| parse_hour | O(1) | O(1) |
| count_by_hour | O(n) | O(1) |
| peak_hour_message | O(n) | O(1) |

So với cách lưu giờ vào list rồi sắp xếp
- Cách 24 ô đếm: O(n) thời gian, O(1) bộ nhớ phụ
- Cách sắp xếp: O(n log n) thời gian, O(n) bộ nhớ phụ
