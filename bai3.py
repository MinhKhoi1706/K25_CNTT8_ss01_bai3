# code ban đầu

# print("HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN")
# name_patient = input("Nhập tên bệnh nhân: ")
# weight = input("Nhập cân nặng bệnh nhân: ")

# print("- KIỂM TRA DỮ LIỆU LƯU TRỮ -")
# print("Bệnh nhân:", name_patient)
# print("Cân nặng đã nhập:", weight)
# print("CẢNH BÁO! Kiểu dữ liệu đang lưu là:", type(weight))

'''
đặc điểm của hàm input() trong Python:
input() luôn trả về dữ liệu kiểu chuỗi (str).

nguyên nhân lỗi:
người dùng nhập số 65.5 nhưng chương trình không ép kiểu dữ liệu, weight được lưu dưới dạng chuỗi (str), làm ảnh hưởng đến việc tính BMI và các phép toán y khoa.
'''

# sửa code

print("HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN")

name_patient = input("Nhập tên bệnh nhân: ")
weight = float(input("Nhập cân nặng bệnh nhân: "))

print("- KIỂM TRA DỮ LIỆU LƯU TRỮ -")
print("Bệnh nhân:", name_patient)
print("Cân nặng đã nhập:", weight)
print("CẢNH BÁO! Kiểu dữ liệu đang lưu là:", type(weight))