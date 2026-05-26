# Phân tích & Thiết kế giải pháp
# Input / Output
# Input:
# name: Họ và tên bệnh nhân (chuỗi)
# age: Tuổi bệnh nhân (số nguyên)
# Output:
# Phiếu khám bệnh điện tử gồm: Tên, Tuổi, Kết quả phân luồng
# Hoặc thông báo lỗi nếu dữ liệu không hợp lệ.
# Quy tắc xử lý
# Kiểm tra lỗi đầu vào:
# Tên trống hoặc chỉ chứa khoảng trắng → báo lỗi.
# Tuổi < 0 hoặc > 150 → báo lỗi.
# Nếu hợp lệ:
# Tuổi < 6 → “ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.”
# Tuổi ≥ 60 → “ƯU TIÊN: Người cao tuổi - Hỗ trợ vào phòng khám Lão khoa.”
# Tuổi từ 6 đến 59 → “KHÁM THƯỜNG: Vui lòng lấy số thứ tự chờ tới lượt tại sảnh.”
# Pseudocode
# Nhập tên, tuổi
# Nếu tên trống hoặc chỉ toàn khoảng trắng → báo lỗi
# Nếu tuổi < 0 hoặc > 150 → báo lỗi
# Ngược lại:
#     Nếu tuổi < 6 → in “ƯU TIÊN: Bệnh nhi”
#     Elif tuổi >= 60 → in “ƯU TIÊN: Người cao tuổi”
#     Else → in “KHÁM THƯỜNG”
# In phiếu khám bệnh (Tên, Tuổi, Kết quả)


print("--- PHÂN LOẠI ƯU TIÊN BỆNH NHÂN ---")

# Nhập dữ liệu
name = input("Nhập họ và tên bệnh nhân: ")
age = int(input("Nhập tuổi bệnh nhân: "))

# Kiểm tra dữ liệu hợp lệ
if name.strip() == "" or age < 0 or age > 150:
    print("Lỗi: Tên không hợp lệ hoặc tuổi nằm ngoài phạm vi (0-150)!")
else:
    # Phân loại theo tuổi
    if age < 6:
        result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
    elif age >= 60:
        result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ vào phòng khám Lão khoa."
    else:
        result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự chờ tại sảnh."

    # In phiếu khám bệnh
    print("\n--- PHIẾU KHÁM BỆNH ---")
    print("Tên bệnh nhân:", name)
    print("Tuổi:", age)
    print("Kết quả phân luồng:", result)

