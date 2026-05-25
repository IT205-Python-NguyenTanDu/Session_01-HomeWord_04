import random
print("--- NHẬP THÔNG TIN BỆNH NHÂN ---")
name_patient =  input(" Nhập tên bệnh nhân: ")
medical_record_code = f"BN{random.randint(1000,9999)}"
clinic = input("Nhập phòng khám cần chuyển tới: ")

print(f"Bệnh nhân: {name_patient} - Mã BA: {medical_record_code} - Chuyển tới: {clinic}")

# 1. Phân tích Input / Output
# Input
# Hệ thống yêu cầu nhân viên lễ tân nhập các thông tin sau:
# Họ và tên bệnh nhân
# → Kiểu dữ liệu: String
# Mã bệnh án
# → Kiểu dữ liệu: String
# Khoa/Phòng khám chỉ định
# → Kiểu dữ liệu: String
# Output
# Sau khi nhập xong, hệ thống hiển thị Phiếu khám bệnh điện tử.
# Bệnh nhân: Họ và tên - Mã BA: Mã bệnh án - Chuyển tới: Phòng khám/khoa
# 2. Đề xuất giải pháp
# Các bước xử lý:
# Hiển thị tiêu đề chương trình
# Nhập thông tin bệnh nhân bằng input()
# Lưu dữ liệu vào biến
# Hiển thị lại thông tin bằng print()
# 3. Thiết kế thuật toán (Pseudocode)
# Bắt đầu chương trình
# Hiển thị tiêu đề
# Nhập họ tên bệnh nhân
# Lưu vào name_patient
# Mã bệnh án được tạo tự động
# Lưu vào medical_record_code
# Nhập khoa/phòng khám
# Lưu vào clinic
# Hiển thị phiếu khám bệnh điện tử
# Kết thúc chương trình