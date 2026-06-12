def show_orders(order_list):
    """
    Duyệt và in danh sách đơn hàng dưới dạng bảng căn lề.
    """
    if len(order_list) == 0:
        print("Hệ thống hiện chưa có đơn hàng nào!")
        return

    print(f"{'MÃ ĐƠN':<10} | {'TÊN ĐẠI LÝ':<25} | {'GIÁ TRỊ (VND)':<20} | {'TRẠNG THÁI'}")
    print("-" * 75)
    for order in order_list:
        print(f"{order['id']:<10} | {order['name']:<25} | {order['price']:<20,} | {order['status']}")

def create_order(order_list):
    """
    Thu thập dữ liệu, validate, bắt lỗi trùng mã và thêm đơn hàng mới vào hệ thống.
    """
    print("--- TẠO MỚI ĐƠN HÀNG ---")
    
    while True:
        order_id = input("Nhập mã đơn hàng: ").strip().upper()
        if len(order_id) > 0:
            break
        print("Mã đơn hàng không được để trống! Vui lòng nhập lại.")

    for order in order_list:
        if order['id'] == order_id:
            print(f"[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống! (ERR-01)")
            return

    while True:
        agent_name = input("Nhập tên đại lý: ").strip().title()
        if len(agent_name) > 0:
            break
        print("Tên đại lý không được để trống! Vui lòng nhập lại.")

    while True:
        try:
            price = int(input("Nhập giá trị đơn hàng (VND): "))
            if price > 0:
                break
            print("Giá trị đơn hàng phải lớn hơn 0! Vui lòng nhập lại.")
        except ValueError:
            print("Vui lòng nhập số nguyên hợp lệ cho giá tiền!")

    new_order = {
        'id': order_id,
        'name': agent_name,
        'price': price,
        'status': 'Unpaid'
    }
    order_list.append(new_order)
    print(f"[Thành công]: Đơn hàng {order_id} đã được tạo thành công!")

def update_payment_status(order_list):
    """
    Tìm kiếm đơn hàng theo mã và ghi đè trạng thái thanh toán kèm theo các mã lỗi quy định.
    """
    print("--- CẬP NHẬT TRẠNG THÁI THANH TOÁN ---")
    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip().upper()

    for order in order_list:
        if order['id'] == order_id:
            if order['status'] == 'Paid':
                print("[Lỗi]: Đơn hàng này đã được thanh toán trước đó! (ERR-04)")
            else:
                order['status'] = 'Paid'
                print(f"[Thành công]: Đơn hàng {order_id} đã được cập nhật trạng thái ĐÃ THANH TOÁN!")
            return

    print(f"[Lỗi]: Không tìm thấy đơn hàng nào có mã [{order_id}]! (ERR-03)")

def calculate_financials(order_list):
    """
    Tính toán doanh thu thực tế (đã thanh toán) và chiết khấu. 
    Return về một Tuple chứa các chỉ số tài chính.
    """
    total_revenue = 0
    for order in order_list:
        if order['status'] == 'Paid':
            total_revenue += order['price']

    if total_revenue >= 100000000:
        discount_percent = 5
    else:
        discount_percent = 0

    discount_amount = int(total_revenue * (discount_percent / 100))

    return (total_revenue, discount_percent, discount_amount)

def main():
    """
    Hàm điều phối trung tâm quản lý vòng lặp menu và xử lý ngoại lệ cấp cao nhất.
    """
    orders = [
        {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
        {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
    ]

    while True:
        print("\n🔴🟡🟢")
        print("QUẢN LÝ ĐƠN HÀNG - AGENT ORDER")
        print("------------------------------------")
        print("1. Xem danh sách đơn hàng hiện có")
        print("2. Tạo mới đơn hàng đại lý")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính tổng doanh thu & Chiết khấu")
        print("5. Thoát chương trình")
        
        try:
            choice = input("\nMời chọn chức năng (1-5): ").strip()
            
            match choice:
                case "1":
                    show_orders(orders)
                case "2":
                    create_order(orders)
                case "3":
                    update_payment_status(orders)
                case "4":
                    revenue, percent, discount = calculate_financials(orders)
                    print("--- BÁO CÁO TÀI CHÍNH DOANH NGHIỆP ---")
                    print(f"+ Tổng doanh thu thực tế (Đã thanh toán): {revenue:,} VND")
                    print(f"+ Tỷ lệ chiết khấu áp dụng: {percent}%")
                    print(f"+ Số tiền chiết khấu đại lý nhận lại: {discount:,} VND")
                case "5":
                    print("Cảm ơn bạn đã sử dụng hệ thống. Chào tạm biệt!")
                    break
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except Exception as e:
            print(f"Đã xảy ra lỗi không xác định: {e}. Vui lòng thử lại.")

if __name__ == "__main__":
    main()