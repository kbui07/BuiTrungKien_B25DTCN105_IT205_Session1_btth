import random

ten_benh_nhan = input("Nhâjp tên bệnh nhân: ")
gioi_tinh = input("Nhập giới tính: ")
nam_sinh = int(input("Nhập năm sinh: "))
so_dien_thoai = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
trieu_chung = input("Nhập triệu chứng ban đầu: ")
chi_phi_kham = float(input("Nhập chi phí khám: "))

so_ngau_nhien = random.randint(100, 999)
ma_benh_nhan = "BN" + str(nam_sinh) + str(so_ngau_nhien)

print("--THẺ BỆNH NHÂN--")
print(f"Mã BN       : {ma_benh_nhan}")
print(f"Tên         : {ten_benh_nhan} {type(ten_benh_nhan)}")
print(f"Giới tính   : {gioi_tinh} {type(gioi_tinh)}")
print(f"Năm sinh    : {nam_sinh} {type(nam_sinh)}")
print(f"Điện thoại  : {so_dien_thoai} {type(so_dien_thoai)}")
print(f"Email       : {email} {type(email)}")
print(f"Triệu chứng : {trieu_chung} {type(trieu_chung)}")
print(f"Chi phí     : {chi_phi_kham} VND {type(chi_phi_kham)}")