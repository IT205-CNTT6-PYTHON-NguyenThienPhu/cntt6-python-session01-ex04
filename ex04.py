# (1) phân tích:
#  Phân tích Input/Output
# - Hàm input() mặc định luôn trả về chuỗi
# - Yêu cầu: Mã bệnh nhân giữ nguyên, Nhiệt độ ép sang số thực, Nhịp tim ép sang số nguyên

# So sánh 2 giải pháp ép kiểu:
# 1. Trực tiếp: float(input())  Code siêu ngắn, tốn ít bộ nhớ
# 2. Gián tiếp: a = input() rồi float(a)  dài dòng, tốn bộ nhớ (2 biến) nhưng dễ dò lỗi hơn
# Giải pháp 1 (Ép kiểu trực tiếp).Code sạch, chạy nhanh và tối ưu bộ nhớ, đáp ứng đúng tính chất cần xử lý tức thì ở Khoa Cấp cứu


# (2) Code
print("=== HỆ THỐNG TIẾP NHẬN BỆNH NHÂN CẤP CỨU ===")
ma_bn = input("Nhập mã bệnh nhân: ")
nhiet_do = float(input("Nhập nhiệt độ cơ thể: "))
nhip_tim = int(input("Nhập nhịp tim: "))
print("\n--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
print(f"Mã bệnh nhân: {ma_bn}")
print(f"Nhiệt độ cơ thể: {nhiet_do} độ C")
print(f"=> Kiểu dữ liệu hệ thống ghi nhận: {type(nhiet_do)}")
print(f"Nhịp tim: {nhip_tim} nhịp/phút")
print(f"=> Kiểu dữ liệu hệ thống ghi nhận: {type(nhip_tim)}")
print("-" * 50)
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")