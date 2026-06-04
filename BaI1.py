# Sau khi chay lenh delivery_orders.insert(0, "GE000") danh sach se dua GE000 len dau 
# Vì sao dòng delivery_orders[1] = "GE002-UPDATED" sửa sai đơn hàng cần cập nhật?

#Lập trình viên tưởng rằng "GE002" vẫn nằm ở index 1 như ban đầu. Nhưng do lệnh insert(0, ...) trước đó đã đẩy vị trí của tất cả phần tử lên 1 nấc, nên index 1 bây giờ đã thuộc về "GE001".

#Sau khi chèn "GE000", "GE002" đang nằm ở index nào?

#"GE002" đã bị đẩy từ index 1 lên index 2.

#Vì sao dòng delivery_orders.remove(3) gây lỗi?

#Vì hàm remove() trong Python tìm kiếm phần tử theo giá trị (value) chứ không phải theo chỉ số (index). Python cố gắng tìm một phần tử có giá trị là con số 3 trong danh sách nhưng không thấy, dẫn đến lỗi ValueError: list.remove(x): x not in list.

#Phương thức remove() xóa phần tử theo giá trị hay theo vị trí?

#Theo giá trị.

#Muốn xóa đơn hàng "GE003-CANCEL", cần viết lệnh như thế nào?

#Bạn có thể dùng: delivery_orders.remove("GE003-CANCEL") (xóa theo giá trị).

#Phương thức pop() có tác dụng gì?

#pop() cắt (xóa) phần tử cuối cùng ra khỏi danh sách và trả về (return) chính giá trị của phần tử đó để chúng ta tái sử dụng. Nếu truyền index vào (ví dụ pop(i)), nó sẽ cắt phần tử tại vị trí i.

#Vì sao chương trình báo lỗi khi in biến transferred_order?

#Vì trong code cũ, lập trình viên gọi delivery_orders.pop() nhưng chỉ để "khơi khơi" chứ không gán kết quả trả về vào bất kỳ biến nào. Do đó, biến transferred_order chưa từng được khởi tạo trong bộ nhớ.

#Muốn lưu lại đơn hàng vừa lấy ra bằng pop(), cần viết lệnh như thế nào?

#Cần sử dụng phép gán: transferred_order = delivery_orders.pop()

# 1. Khởi tạo danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# 2. Thêm đơn hàng mới vào cuối danh sách
# Trạng thái list: ['GE001', 'GE002', 'GE003-CANCEL', 'GE004']
delivery_orders.append("GE004")

# 3. Chèn đơn hàng hỏa tốc vào đầu danh sách (Index 0)
# Trạng thái list: ['GE000', 'GE001', 'GE002', 'GE003-CANCEL', 'GE004']
delivery_orders.insert(0, "GE000")

# 4. Sửa mã đơn hàng GE002 thành GE002-UPDATED 
# Lúc này "GE002" đã chuyển dịch sang vị trí Index 2
delivery_orders[2] = "GE002-UPDATED"

# 5. Xóa đơn hàng bị khách hủy bằng đúng giá trị của nó
delivery_orders.remove("GE003-CANCEL")

# 6. Lấy đơn hàng cuối cùng (GE004) ra và lưu vào biến để bàn giao
transferred_order = delivery_orders.pop()

# --- Hiển thị kết quả ra Console ---
print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)