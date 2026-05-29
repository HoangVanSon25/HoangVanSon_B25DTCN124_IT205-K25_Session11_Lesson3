#  Phân tích và thiết kế giải pháp

# Phân tích Input/Output: Xác định rõ dữ liệu đầu vào (kiểu dữ liệu):
# - product_id: chuỗi
# - product_name: chuỗi
# - price: số nguyên
# - quantity: số nguyên
# Dữ liệu đầu ra mong đợi:
# - Danh sách sản phẩm được hiển thị hoặc cập nhật

# Đề xuất giải pháp: Cách sử dụng các hàm: dùng các hàm để thực hiện các chức năng như hiển thị, thêm, cập nhật và xóa sản phẩm.
# phương thức hợp lệ: dùng hàm strip() để loại bỏ khoảng trắng thừa, dùng isdigit() để kiểm tra giá và số lượng có phải là số nguyên dương hay không.
# kiểm tra dữ liệu hợp lệ và các bước thực hiện chương trình:
# 1. Hiển thị danh sách sản phẩm: Kiểm tra nếu danh sách rỗng thì thông báo, ngược lại hiển thị thông tin sản phẩm.
# 2. Thêm sản phẩm mới: Kiểm tra mã sản phẩm có bị trùng hay không, nếu trùng thì thông báo lỗi, nếu không trùng thì kiểm tra giá và số lượng có hợp lệ hay không, nếu hợp lệ thì thêm sản phẩm vào danh sách.
# 3. Cập nhật thông tin sản phẩm: Kiểm tra mã sản phẩm cần cập nhật có tồn tại hay không, nếu không tồn tại thì thông báo lỗi, nếu tồn tại thì kiểm tra giá và số lượng mới có hợp lệ hay không, nếu hợp lệ thì cập nhật thông tin sản phẩm.
# 4. Xóa sản phẩm theo mã: Kiểm tra mã sản phẩm cần xóa có tồn tại hay không, nếu không tồn tại thì thông báo lỗi, nếu tồn tại thì xóa sản phẩm khỏi danh sách.

# Thiết kế thuật toán: Viết Pseudocode hoặc mô tả luồng chương trình:
# Khởi tạo danh sách sản phẩm với một số sản phẩm mẫu
# Hiển thị menu chức năng và yêu cầu người dùng chọn chức năng
# Sử dụng vòng lặp để xử lý các chức năng cho đến khi người dùng chọn
# thoát chương trình
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    
    choose = input("Vui lòng chọn chức năng (1-5): ").strip()
    
    # 1. Hiển thị danh sách sản phẩm
    if choose == "1":
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for index, product in enumerate(product_list, start=1):
                print(f"{index}. Mã SP: {product['product_id']:<10} | Tên: {product['product_name']:<20} | Giá: {product['price']:<10} | Số lượng: {product['quantity']}")
                
    # 2. Thêm sản phẩm mới
    elif choose == "2":
        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        
        is_duplicate = False
        for product in product_list:
            if product["product_id"] == product_id:
                is_duplicate = True
                break
        
        if is_duplicate:
            print("Mã sản phẩm bị trùng")
            continue
            
        product_name = input("Nhập tên sản phẩm: ").strip()
        price_input = input("Nhập giá sản phẩm: ").strip()
        quantity_input = input("Nhập số lượng sản phẩm: ").strip()
        
        if not (price_input.isdigit() and int(price_input) > 0) or not (quantity_input.isdigit() and int(quantity_input) > 0):
            print("Giá/Số lượng không hợp lệ")
            continue
            
        new_product = {
            "product_id": product_id,
            "product_name": product_name,
            "price": int(price_input),
            "quantity": int(quantity_input)
        }
        product_list.append(new_product)
        print("Thêm sản phẩm thành công")
        
    # 3. Cập nhật thông tin sản phẩm
    elif choose == "3":
        update_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        
        found_product = None
        for product in product_list:
            if product["product_id"] == update_id:
                found_product = product
                break
                
        if found_product is None:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")
        else:
            new_name = input("Nhập tên sản phẩm mới: ").strip()
            new_price = input("Nhập giá sản phẩm mới: ").strip()
            new_qty = input("Nhập số lượng sản phẩm mới: ").strip()
            
            if not (new_price.isdigit() and int(new_price) > 0) or not (new_qty.isdigit() and int(new_qty) > 0):
                print("Giá/Số lượng không hợp lệ")
            else:
                found_product["product_name"] = new_name
                found_product["price"] = int(new_price)
                found_product["quantity"] = int(new_qty)
                print("Cập nhật thông tin sản phẩm thành công!")
                
    # 4. Xóa sản phẩm theo mã
    elif choose == "4":
        delete_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        
        found_product = None
        for product in product_list:
            if product["product_id"] == delete_id:
                found_product = product
                break
                
        if found_product is None:
            print("Không tìm thấy mã sản phẩm cần xoá!")
        else:
            product_list.remove(found_product)
            print("Xóa sản phẩm thành công!")
            
    # 5. Thoát chương trình
    elif choose == "5":
        print("Thoát chương trình.")
        break
    
    else:
        print('"Lựa chọn không hợp lệ", vui lòng nhập lại!')