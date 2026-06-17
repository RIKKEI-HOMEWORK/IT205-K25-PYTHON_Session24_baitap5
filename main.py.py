class MenuItem:
    service_charge = 0.0

    def __init__(self, item_id, item_name, base_price):
        self.item_id = item_id
        self.item_name = item_name.title()
        self.__base_price = base_price
        self.__is_available = True

    @property
    def base_price(self):
        return self.__base_price

    @base_price.setter
    def base_price(self, value):
        if value > 0:
            self.__base_price = value
        else:
            print("Giá đồ uống phải lớn hơn 0!")

    @property
    def is_available(self):
        return self.__is_available

    def toggle_availability(self):
        self.__is_available = not self.__is_available

    def calculate_selling_price(self):
        return int(self.__base_price * (1 + MenuItem.service_charge))

    @classmethod
    def update_service_charge(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.service_charge = new_rate
            print("Cập nhật phụ phí dịch vụ thành công!")
        else:
            print("Phụ phí không hợp lệ!")

    @staticmethod
    def is_valid_item_id(item_code):
        return (
            len(item_code) == 4
            and item_code[:2].isalpha()
            and item_code[:2].isupper()
            and item_code[2:].isdigit()
        )


menu_db = [
    MenuItem("CF01", "Cà Phê Đen", 30000),
    MenuItem("CF02", "Bạc Xỉu", 45000),
    MenuItem("TE01", "Trà Đào Cam Sả", 50000)
]


def find_item(code):
    for item in menu_db:
        if item.item_id == code:
            return item
    return None


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
    print("1. Xem thực đơn & Giá niêm yết")
    print("2. Thêm món mới vào menu")
    print("3. Cập nhật trạng thái (Hết hàng/Còn hàng)")
    print("4. Điều chỉnh giá gốc của món")
    print("5. Cập nhật phụ phí dịch vụ toàn hệ thống")
    print("6. Thoát chương trình")

    choice = input("Chọn chức năng (1-6): ")

    if choice == "1":
        print("\n--- THỰC ĐƠN RIKKEI COFFEE ---")
        for i, item in enumerate(menu_db, 1):
            status = "Đang bán" if item.is_available else "Hết hàng"
            print(f"{i}. Mã: {item.item_id} | Tên: {item.item_name:<18} | "
                  f"Trạng thái: {status:<8} | Giá niêm yết: {item.calculate_selling_price():,} VNĐ")

    elif choice == "2":
        print("\n--- THÊM MÓN MỚI ---")
        code = input("Nhập mã món: ").strip().upper()

        if not MenuItem.is_valid_item_id(code):
            print("Mã món không hợp lệ!")
            print("Mã món phải gồm 2 chữ cái in hoa và 2 chữ số. Ví dụ: CF01.")
            continue

        if find_item(code):
            print("Mã món đã tồn tại!")
            continue

        name = input("Nhập tên món: ")
        try:
            price = int(input("Nhập giá gốc: "))
        except ValueError:
            print("Giá không hợp lệ!")
            continue

        if price <= 0:
            print("Giá không hợp lệ!")
            continue

        menu_db.append(MenuItem(code, name, price))
        print("Thêm món mới thành công!")

    elif choice == "3":
        code = input("Nhập mã món cần cập nhật: ").strip().upper()
        item = find_item(code)

        if item:
            item.toggle_availability()
            text = "ĐANG BÁN" if item.is_available else "HẾT HÀNG"
            print(f">> Đã cập nhật {item.item_name} thành {text}!")
        else:
            print("Không tìm thấy món!")

    elif choice == "4":
        code = input("Nhập mã món: ").strip().upper()
        item = find_item(code)

        if not item:
            print("Không tìm thấy món!")
            continue

        try:
            new_price = int(input("Nhập giá mới: "))
        except ValueError:
            print("Giá không hợp lệ!")
            continue

        old = item.base_price
        item.base_price = new_price
        if item.base_price != old:
            print("Cập nhật giá gốc thành công!")

    elif choice == "5":
        print(f"Phụ phí hiện tại: {MenuItem.service_charge*100:.0f}%")
        try:
            rate = float(input("Nhập phụ phí mới: "))
        except ValueError:
            print("Không hợp lệ!")
            continue

        MenuItem.update_service_charge(rate)

    elif choice == "6":
        print("Cảm ơn bạn đã sử dụng hệ thống Rikkei Coffee!")
        break

    else:
        print("Lựa chọn không hợp lệ!")
