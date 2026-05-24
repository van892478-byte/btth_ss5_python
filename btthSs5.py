while True:
    so_luong = int(input("Nhập số lượng nhân viên: "))
    if so_luong > 0:
        break
    print("Số lượng không hợp lệ, vui lòng nhập lại!")

# Vòng lặp ngoài: Duyệt qua từng nhân viên
for i in range(so_luong):
    print() # In dòng trống để format đẹp như ảnh ví dụ
    
    ten = input("Nhập tên nhân viên: ")
    ngay_lam = int(input("Nhập số ngày làm: "))
    
    # 4.3 Kiểm tra dữ liệu hợp lệ (Dùng continue để bỏ qua)
    if ngay_lam < 0 or ngay_lam > 22:
        print("Dữ liệu không hợp lệ")
        continue
        
    # 4.4 Kiểm tra nhân viên nghỉ toàn bộ
    if ngay_lam == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        continue
        
    # 4.5 Vẽ biểu đồ (Bắt buộc dùng Nested loop)
    print(f"{ten}: ", end="")
    # Vòng lặp trong: In dấu * tương ứng số ngày làm
    for j in range(ngay_lam):
        print("*", end="")
    print() # Xuống dòng sau khi vẽ xong
    
    # 4.6 Thống kê mức độ làm việc
    if ngay_lam >= 18:
        print("Làm việc chăm chỉ")
    elif ngay_lam < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")