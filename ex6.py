# Nhập chuỗi số thập phân
number_str = input("Nhập một số thập phân: ")

# Chuyển sang float
number_float = float(number_str)

# Làm tròn và chuyển sang số nguyên
rounded_number = int(round(number_float))

# In kết quả
print("Số sau khi làm tròn và chuyển thành số nguyên:", rounded_number)