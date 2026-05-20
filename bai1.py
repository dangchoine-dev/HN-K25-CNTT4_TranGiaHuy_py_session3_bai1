print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")
total_budget = 0
for employee_number in range(1, 4):
    print(f"Đang xử lý nhân viên số {employee_number}")
    # Nhập mức lương
    salary = int(input("Nhập mức lương (VND): "))
    # Cộng dồn vào tổng ngân sách
    total_budget += salary  # cách viết gọn và chuẩn
# Sau khi nhập xong 3 người, in tổng tiền ra man hinh
print(f"KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ: {total_budget} VND")