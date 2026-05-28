# khởi tạo biến cộng dồn trong vòng lặp, khiến biến bị tạo lại mỗi lần lặp
# for employee_number in range(1, 4):
#     total_budget = 0
#     print(f"Đang xử lý nhân viên số {employee_number}")
#     salary = int(input("Nhập mức lương (VNĐ): "))
#     total_budget = total_budget + salary
# đặt ngoài vòng lặp để giữ được giá trị cộng dồn
total_budget = 0
for employee_number in range(1, 4):
    print(f"Đang xử lý nhân viên số {employee_number}")
    salary = int(input("Nhập mức lương: "))
    total_budget = total_budget + salary
print(f"TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ: {total_budget} VNĐ")