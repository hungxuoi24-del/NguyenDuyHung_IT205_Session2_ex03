# Nhập thông tin bệnh nhân
patient_name = input("Nhập họ và tên bênh nhân: ")
age = int(input("Nhập tuổi của bệnh nhân: "))

# Kiểm tra điều kiện xếp loại
if age < 0 or age > 150:
    print("Lỗi: Tuổi không hợp lệ!")
elif not patient_name.strip():
    print("Lỗi: Tên bệnh nhân không hợp lệ!")
else:
    if age < 6:
        status = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
    elif age > 80:
        status = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
    else:
        status = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

    # In ra kết quả
    print("--- PHIẾU KHÁM BỆNH ---")
    print(f"Tên bệnh nhân: {patient_name}")
    print(f"Tuổi: {age} tuổi")
    print(f"Kết quả: {status}")    
        