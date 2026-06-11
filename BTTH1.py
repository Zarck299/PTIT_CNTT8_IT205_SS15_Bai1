inventory_stock = 100
total_revenue = 0.0

#chuc nang 1
def add_stock(amount):
    global inventory_stock
    #tính toán inventory_stock
    inventory_stock += amount
    """
    Số lượng hàng muốn thêm =>
        + số lượng đồ(int) >= 0
        => Nhập bao nhiêu hàng
        => tồn kho hiện tại
    """
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")

#chuc nang 2
#khối tính hóa đơn
def process_sale(quantity):
    if quantity > inventory_stock:
        print("Lượng mua vượt quá số hàng tồn kho!")
        return False
    return True
    #kiểm tra inventory_stock có giá trị và chuyển qua bước 3
#khối tính toán chi phí
def calculate_final_price(quantity, price):
    subtotal = quantity * price
    discount = 0
    if subtotal >= 1000:
        discount = subtotal * 0.1
    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat
    return final_total, subtotal, vat, discount
#chuc nang 3
def print_report():
    """
    Tiêu đề hàm: xem thông tin báo cáo
    """
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")
    pass
def main():
    global inventory_stock
    global total_revenue
    while True:
        print("========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=================================================")
        choice = int(input("Hãy nhập lựa chọn của bạn: "))
        if choice == 1:
            print("--- NHẬP HÀNG ---")
            try:
                amount = int(input("Hãy nhập lượng hàng bạn muốn thêm: "))
                if amount <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue
                add_stock(amount)
            except ValueError:
                print("Vui lòng nhập đúng kiểu dữ liệu số.")
        elif choice == 2:
            try:
                quantity = int(input("Nhập số lượng mua: "))
                price = float(input("Nhập đơn giá ($): "))
            except ValueError:
                print("Vui lòng nhập đúng kiểu dữ liệu số.")
                continue
            if quantity <= 0 or price <= 0:
                print("Dữ liệu nhập vào phải lớn hơn 0.")
                continue
            if process_sale(quantity):
                final_total, subtotal, vat, discount = \
                    calculate_final_price(quantity, price)
                inventory_stock -= quantity
                total_revenue += final_total
                print("-> Hóa đơn chi tiết:")
                print(f"Số lượng: {quantity} | Đơn giá: ${price}")
                print(f"Tạm tính: ${subtotal}")
                print(f"Giảm giá (10%): ${discount}")
                print(f"Thuế VAT (8%): ${vat}")
                print(f"Tổng thanh toán: ${final_total}")
                print("Đã bán thành công!")
        elif choice == 3:
            print_report()
        elif choice == 4:
            print("Đang thoát chương trình...Thoát thành công!!!")
            break
        else:
            print("Lựa chọn không hợp lệ, hãy nhập lại!!!")
            continue
main()