# input: Lựa chọn menu str, Mã sản phẩm str, Tên sản phẩm str, Số lượng int, Đơn giá int
# Output: Danh sách sản phẩm trong giỏ hàng, Tổng số lượng sản phẩm, Tổng tiền giỏ hàng, thông báo thêm, cập nhật, xóa thành công hoặc lỗi

# Đề xuất giải pháp:
# Chuẩn hóa mã sản phẩm bằng .strip().upper()
# Kiểm tra mã sản phẩm tồn tại bằng vòng lặp hoặc for-else
# Kiểm tra số lượng và đơn giá bằng isdigit()
# Nếu sản phẩm đã tồn tại thì cộng dồn số lượng
# Nếu chưa tồn tại thì dùng append() để thêm mới
# Dùng remove() hoặc pop() để xóa sản phẩm
# Dùng vòng lặp để tính tổng số lượng và tổng tiền

# luồng, các bước:
# Hiển thị menu
# Lặp cho đến khi chọn 5:
#     Nhập lựa chọn
#     Nếu 1:
#         Hiển thị giỏ hàng
#         Tính tổng số lượng
#         Tính tổng tiền
#     Nếu 2:
#         Nhập thông tin sản phẩm
#         Kiểm tra dữ liệu
#         Nếu mã đã tồn tại:
#             Cộng dồn số lượng
#         Ngược lại:
#             Thêm sản phẩm mới
#     Nếu 3:
#         Nhập mã sản phẩm
#         Tìm sản phẩm
#         Nếu tồn tại:
#             Cập nhật số lượng
#         Ngược lại:
#             Báo lỗi
#     Nếu 4:
#         Nhập mã sản phẩm
#         Tìm và xóa sản phẩm
#         Nếu không tìm thấy:
#             Báo lỗi
#     Nếu 5:
#         Thoát chương trình
#     Ngược lại:
#         Báo lựa chọn không hợp lệ

cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True:
    choice = input('''
==================================================
          SHOPEE CART MANAGEMENT SYSTEM
==================================================
1. Xem chi tiết giỏ hàng & Tính tổng tiền
2. Thêm sản phẩm mới / Cộng dồn số lượng
3. Cập nhật số lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
==================================================
Mời bạn chọn chức năng (1-5): ''').strip()
    
    match choice:
        case "1":
            if not cart_items:
                print("Giỏ hàng đang trống")
                continue
            
            total_price = 0
            total_quantity = 0
            print("=== CHI TIẾT GIỎ HÀNG ===")
            print(f"{'STT':<5} | {'Mã SP':<6} | {'Tên sản phẩm':<20} | {'SL':<4} | {'Đơn Giá':<15} | Thành Tiền")
            print("="*80)
            for index, item in enumerate(cart_items):
                print(f"{index+1:<5} | {item['id']:<6} | {item['name']:<20} | {item['number']:<4} | {f'{item['price']:,}đ':<15} | {item['number']*item['price']:,}đ")
                total_price += item["number"]*item["price"]
                total_quantity += item["number"]
            print("="*80)
            print(f"=> Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
            print(f"=>TỔNG TIỀN THANH TOÁN {total_price:,}đ")

        case "2":
            while True:
                add_id = input("Nhập mã sản phẩm: ").strip().upper()

                if add_id == "":
                    print("Ko được để trống")
                    continue
                break

            while True:
                new_name = input("Nhập tên sản phẩm: ").strip()

                if new_name == "":
                    print("Ko được để trống")
                    continue
                break
            
            while True:
                new_number = input("Nhập số lượng: ").strip()

                if not new_number.lstrip("-").isdigit():
                    print("Vui lòng nhập số")
                    continue

                new_number = int(new_number)

                if new_number <= 0:
                    print("Phải > 0")
                    continue
                break

            while True:
                new_price = input("Nhập đơn giá: ").strip()

                if not new_price.lstrip("-").isdigit():
                    print("Vui lòng nhập số")
                    continue

                new_price = int(new_price)

                if new_price < 0:
                    print("Phải >= 0")
                    continue
                break

            found = False

            for item in cart_items:
                if item["id"] == add_id:
                    item["number"] += new_number
                    found = True
                    print("Đã tăng số lượng trong giỏ hàng")
                    break
            
            if not found:
                cart_items.append({
                    "id": add_id,
                    "name" : new_name,
                    "number": new_number,
                    "price": new_price
                })
                print("Đã thêm sản phẩm mới vào giỏ")

        case "3":
            while True:
                update_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()

                if update_id == "":
                    print("Ko được để trống")
                    continue
                break
            
            found = False

            for item in cart_items:
                if item["id"] == update_id:
                    while True:
                        new_number = input("Nhập số lượng: ").strip()

                        if not new_number.lstrip("-").isdigit():
                            print("Vui lòng nhập số")
                            continue

                        new_number = int(new_number)

                        if new_number <= 0:
                            print("Phải > 0")
                            continue
                        break

                    item["number"] = new_number

                    found = True
                    print("Đã cập nhật thành công")
                    break
            
            if not found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
            
        case "4":
            while True:
                delete_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()

                if delete_id == "":
                    print("Ko được để trống")
                    continue
                break
            
            found = False          

            for item in cart_items:
                if item["id"] == delete_id:
                    cart_items.remove(item)
                    print("Đã xóa thành công")
                    found = True
                    break
            if not found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        case "5":
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn ko hợp lệ, vui lòng chọn 1-5")