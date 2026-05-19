'''Input
Người dùng nhập: Họ tên bệnh nhân (kiểu chuỗi)
                Tuổi bệnh nhân (kiểu số nguyên)
Output
Hệ thống in phiếu khám gồm: Tên bệnh nhân
                            Tuổi
                            Kết quả phân luồng'''
'''Đề xuất giải pháp
Chương trình sẽ dùng: if, elif, else
để: Kiểm tra dữ liệu có hợp lệ không 
    Phân loại bệnh nhân theo tuổi'''
'''Bắt đầu-> Nhập tên-> Nhập tuổi-> Nếu tên rỗng hoặc chỉ có khoảng trắng: In lỗi-> Ngược lại nếu tuổi < 0 hoặc tuổi > 150:In lỗi
Ngược lại
    Nếu tuổi < 6
        Xếp loại bệnh nhi
    Elif tuổi >= 80
        Xếp loại người cao tuổi
    Else
        Khám thường
    In phiếu khám'''
    
print("HỆ THỐNG PHÂN LUỒNG BỆNH NHÂN")
name = input("Nhập họ tên bệnh nhân:")
age = int(input("Nhập tuổi bệnh nhân:"))
if name.strip() == "" or age < 0 or age > 150:
    print("LỖI: Tên không hợp lệ hoặc tuổi không hợp lý!")
else:
    if age < 6:
        result = "ƯU TIÊN: Bệnh nhi - Chuyển phòng khám Nhi"
    elif age >= 80:
        result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn"
    else:
        result = "KHÁM THƯỜNG: Lấy số và chờ tới lượt"
    print("\nPHIẾU KHÁM BỆNH")
    print("Họ tên:", name)
    print("Tuổi:", age)
    print("Kết quả:", result)