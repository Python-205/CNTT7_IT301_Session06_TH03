# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Xem đơn | Không có | Mỗi đơn in số thứ tự, mã, trạng thái và tiền; cuối cùng in tổng số đơn | Rỗng: Chưa có đơn nào. |
| Nhận đơn | Mã PC + 4 chữ số, tiền nguyên dương | Thêm đơn trạng thái MOI ở cuối | Mã sai: Mã đơn phải có dạng PC và 4 chữ số; tiền sai: Số tiền phải là số nguyên dương |
| Hủy đơn | Mã đơn | Mọi đơn cùng mã đang MOI chuyển sang HUY; trả về số đơn hủy | Không có đơn chờ: Không có đơn <MÃ> đang chờ |
| Bỏ đơn hủy | Chọn 1 ở menu dọn | Xóa các đơn HUY, giữ thứ tự các đơn MOI; in số bị bỏ và số còn lại | Danh sách rỗng hoặc không có đơn hủy vẫn hợp lệ |
| Gộp đơn trùng | Chọn 2 ở menu dọn | Giữ đơn đầu của mỗi nhóm mã trùng liền nhau | A, B, A không gộp |
| Đảo thứ tự | Chọn 3 ở menu dọn | Đổi thứ tự từ đầu đến cuối tại chỗ | Rỗng hoặc một phần tử không lỗi |
| Thoát | Chọn 5 | Đã chốt danh sách đơn. Tạm biệt! | Menu chính sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.; menu phụ sai: Lựa chọn không hợp lệ. |

Mã được bỏ khoảng trắng hai đầu và đổi sang chữ hoa. Tiền phải đổi được thành số nguyên lớn hơn 0.

## 2. Luồng chương trình

1. Tạo bản sao 9 đơn mẫu.
2. In menu chính và lặp đến khi chọn thoát.
3. Khi nhận đơn, xác thực mã rồi tiền; chỉ sau khi hợp lệ mới thêm đơn.
4. Khi hủy, đổi trạng thái của mọi đơn cùng mã đang MOI. Nếu không đổi được đơn nào thì báo lỗi.
5. Menu dọn gọi riêng một trong ba thuật toán: nén và cắt đơn hủy, nén nhóm mã trùng kề nhau, hoặc đổi chỗ hai đầu.
6. Lỗi được bắt tại menu, in rõ thông báo và tiếp tục chạy.

## 3. Chạy tay compact trên 9 đơn mẫu

Mảng ban đầu: PC1001(MOI), PC1002(HUY), PC1003(MOI), PC1003(MOI), PC1004(HUY), PC1005(MOI), PC1005(MOI), PC1005(MOI), PC1006(MOI).

Trong lượt đọc, đơn MOI được ghi ổn định về đầu; đơn HUY được giữ tạm để đặt vào phần đuôi sau khi lượt đọc kết thúc. Một phép gán được đếm khi code thực sự ghi một phần tử vào ô khác.

| Chỉ số đọc | Chỉ số ghi sau bước | Mảng mã sau bước (các đơn HUY tạm ở cuối được hoàn tất sau lượt đọc) | Gán tích lũy |
|---:|---:|---|---:|
| 0 (PC1001, MOI) | 1 | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 0 |
| 1 (PC1002, HUY) | 1 | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 0 |
| 2 (PC1003, MOI) | 2 | PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 1 |
| 3 (PC1003, MOI) | 3 | PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 2 |
| 4 (PC1004, HUY) | 3 | PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 2 |
| 5 (PC1005, MOI) | 4 | PC1001, PC1003, PC1003, PC1005, PC1004, PC1005, PC1005, PC1005, PC1006 | 3 |
| 6 (PC1005, MOI) | 5 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1005, PC1005, PC1006 | 4 |
| 7 (PC1005, MOI) | 6 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1005, PC1005, PC1006 | 5 |
| 8 (PC1006, MOI) | 7 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1005, PC1006 | 6 |
| Đặt PC1002, PC1004 vào phần đuôi | 9 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1002, PC1004 | 8 |

Kết quả: có 7 đơn MOI ở đầu, giữ nguyên thứ tự tương đối; 2 đơn HUY ở cuối. Số phép gán thực tế là 8.

## 4. remove trong vòng lặp và dồn tại chỗ

Với 200.000 đơn xen kẽ MOI, HUY và bắt đầu bằng MOI, xóa từng đơn HUY bằng remove sẽ dịch lần lượt 199.998, 199.996, ..., 0 phần tử, tổng cộng 9.999.900.000 lượt dịch. Thời gian tăng theo O(n²).

| Cách | Phần tử được dời/gán | Big-O |
|---|---:|---|
| remove trong vòng lặp | 9.999.900.000 lượt dịch cho mẫu 200.000 đơn xen kẽ | O(n²) |
| Dồn tại chỗ bằng chỉ số đọc/ghi | 99.999 phép gán khi 100.000 đơn MOI xen kẽ đơn HUY; sau đó cắt đuôi một lần | O(n) |

del orders[k:] chỉ chạy một lần ở cuối: nó cắt phần đuôi không còn dùng sau khi các đơn MOI đã được nén về đầu. Việc cắt đuôi không phải xóa lặp từng phần tử ở giữa nên không làm toàn bộ phần sau dịch lại nhiều lần.

