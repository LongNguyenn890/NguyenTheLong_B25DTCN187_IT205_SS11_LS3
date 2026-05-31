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
    print('''
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình
''')
    
    choice = int(input('Nhập lựa chọn của bạn: '))

    match choice:
        
        case 1:

            if product_list == []:
                print('Danh sách sản phẩm hiện đang rỗng.')
            else:

                for index, product in enumerate(product_list,start = 1):

                    print(f'{index}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Số lượng: {product['quantity']}')

        case 2:

            product_id = input('Nhập mã sản phẩm: ').strip().upper()

            found = False
            product_need_import = {}
            for product in product_list:
                if product_id == product["product_id"]:
                    found = True
                    product_need_import = product
                    break

            if found == True:
                print('Mã id không được trùng !')
                continue

            product_name = input('Nhập tên sản phẩm: ')
            price = input('Nhập giá sản phẩm: ')
            quantity = input('Nhập số lượng sản phẩm: ')

            if quantity <= 0:
                print('Số lượng nhập vào không hợp lệ !')
                continue

            new_product = {
                "product_id": product_id,
                "product_name": product_name,
                "price": price,
                "quantity": quantity
            }

            product_list.append(new_product)

            print('Thêm sản phẩm thành công !')

        case 3:

            product_id = input('Nhập mã sản phẩm cần cập nhật: ').strip().upper()

            found = False
            for product in product_list:
                if product_id == product["product_id"]:
                    found = True
                    product["product_name"] = input('Nhập tên sản phẩm: ')
                    product["price"] = int(input('Nhập giá sản phẩm: '))
                    product["quantity"] = int(input('Nhập số lượng sản phẩm: '))
                    break

            if found == False:
                print('Không tìm thấy mã sản phẩm cần cập nhật!')

        case 4:

            product_id = input('Nhập mã sản phẩm cần xóa: ').strip().upper()

            found = False

            for product in product_list:
                if product_id == product["product_id"]:
                    found = True
                    product_list.remove(product)
                    print('Xóa sản phẩm thành công!')
                    break

            if found == False:
                print('Không tìm thấy mã sản phẩm!')
                

        case 5:
            print('Bạn đã thoát khỏi chương trình !')
            break

        case _:
            print('Vui lòng nhập lại !')
