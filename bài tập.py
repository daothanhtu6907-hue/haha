# Tính lãi suất tiết kiệm 12 tháng

tien_goc = float(input("Nhập số tiền gửi: "))
lai_suat = float(input("Nhập lãi suất (%/năm): "))

# Tính tiền lãi sau 12 tháng
# Vì đây là lãi suất đơn 12 tháng, hệ số thời gian là 1 năm
Tien_lai = tien_goc * (lai_suat / 100) * 1
tong_tien = tien_goc + Tien_lai

print("Tiền lãi sau 12 tháng:", format(Tien_lai, ",.0f"), "VND")
print("Tổng tiền nhận được:", format(tong_tien, ",.0f"), "VND")
