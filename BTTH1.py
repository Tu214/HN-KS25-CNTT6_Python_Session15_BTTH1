
inventory_stock = 100  # Biến Global
total_revenue = 0.0    # Biến Global


def add_stock(amount):
    """
    amount: Biến Local (Tham số truyền vào hàm)
    """
    global inventory_stock # Khai báo sử dụng biến Global để ghi đè
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")


def process_sale(quantity):
    """
    quantity: Biến Local (Tham số truyền vào hàm)
    """
    global inventory_stock # Gọi biến Global để kiểm tra số lượng
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return False
    return True


def calculate_final_price(quantity, price):
    """
    quantity, price: Biến Local (Tham số truyền vào hàm)
    """
    # subtotal, discount, vat_tax, final_total: Tất cả là biến Local 
    subtotal = quantity * price
    discount = 0.0
    
    if subtotal >= 1000:
        discount = subtotal * 0.10
        
    total_after_discount = subtotal - discount
    vat_tax = total_after_discount * 0.08
    final_total = total_after_discount + vat_tax
    
    return subtotal, discount, vat_tax, final_total # Trả giá trị Local ra ngoài


def print_report():
    """Docstring: Hàm in ra báo cáo trạng thái của 2 biến toàn cục."""
    global inventory_stock, total_revenue # Gọi 2 biến Global để đọc dữ liệu
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue:.1f}")


while True:
    print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
    print("1. Nhập thêm hàng vào kho")
    print("2. Bán hàng (Tính toán hóa đơn)")
    print("3. Xem báo cáo tổng quan")
    print("4. Thoát chương trình")
    print("=================================================")
    
    # choice: Biến Local của luồng chạy chính
    choice = input("Chọn chức năng (1-4): ").strip()
    
    if choice == "1":
        print("--- NHẬP HÀNG ---")
        try:
            amount = int(input("Nhập số lượng sản phẩm muốn thêm: ")) # amount: Biến Local
            if amount <= 0:
                print("Dữ liệu nhập vào phải lớn hơn 0.")
                continue
            
            add_stock(amount) # Truyền biến Local vào hàm
            
        except ValueError:
            print("Lỗi: Vui lòng nhập vào một số nguyên hợp lệ.")
    elif choice == "2":
        print("--- BÁN HÀNG ---")
        try:
            quantity = int(input("Nhập số lượng mua: ")) # quantity: Biến Local
            if quantity <= 0:
                print("Dữ liệu nhập vào phải lớn hơn 0.")
                continue
                
            if not process_sale(quantity):
                continue 
                
            price = float(input("Nhập đơn giá ($): ")) # price: Biến Local
            if price <= 0:
                print("Dữ liệu nhập vào phải lớn hơn 0.")
                continue
            
            subtotal, discount, vat_tax, final_total = calculate_final_price(quantity, price)
            
            inventory_stock -= quantity
            total_revenue += final_total 
            
            print("-> Hóa đơn chi tiết:")
            print(f"Số lượng: {quantity} | Đơn giá: ${price:.1f}")
            print(f"Tạm tính: ${subtotal:.1f}")
            print(f"Giảm giá (10%): ${discount:.1f}")
            print(f"Thuế VAT (8%): ${vat_tax:.1f}")
            print(f"Tổng thanh toán: ${final_total:.1f}")
            print("Đã bán thành công!")
            
        except ValueError:
            print("Lỗi: Số lượng phải là số nguyên và đơn giá phải là số thực.")
    elif choice == "3":
        print_report()
    elif choice == "4":
        print("Cảm ơn bạn đã sử dụng hệ thống! Đang thoát...")
        break

    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.")