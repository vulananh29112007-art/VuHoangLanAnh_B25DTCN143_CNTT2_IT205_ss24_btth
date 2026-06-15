from tabulate import tabulate
class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True
    @property
    def price(self):
        return self.__price
    
    def toggle_available(self):
        self.is_available = not self.is_available
menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]
def display_menu():
    if not menu:
        print("thực đơn đang trống")
        return
    table_data = []
    for drink in menu:
        status = "Đang bán" if drink.is_available else "Ngừng bán"
        table_data.append([drink.code,drink.name,drink.price,status])
    print("--- DANH SÁCH ĐỒ UỐNG ---")
    print(tabulate(table_data,headers=["Mã món", "Tên món", "Giá bán", "Trạng thái"],tablefmt="github"))
def add_drink():
    code = input("nhập mã món: ")
    for drink in menu:
        if drink.code == code:
            print("mã món đã tồn tại trong hệ thống")
            return
    name = input("nhập tên món: ")
    try:
        price = float(input("nhập giá bán: "))
        if price <= 0:
            print("giá bán không hợp lệ")
            return
    except ValueError:
        print("giá bán không hợp lệ")
        return
    new_drink = Drink(code, name, price)
    menu.append(new_drink)
    print(f"đã thêm món {name} vào thực đơn")
def update_status():
    code = input("nhập mã món cần cập nhật: ")
    for drink in menu:
        if drink.code == code:
            drink.toggle_available()
            status = ("Đang bán"
                    if drink.is_available
                    else "Ngừng bán")
            print(f"đã cập nhật trạng thái món {code}")
            print(f"trạng thái hiện tại: {status}")
            return
    print("không tìm thấy mã món này")
if __name__ == "__main__":
    while True:
        print("=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
        print("1. xem danh sách đồ uống")
        print("2. thêm đồ uống mới")
        print("3. cập nhật trạng thái kinh doanh")
        print("4. thoát chương trình")
        print("==============================================")
        choice = input("chọn chức năng (1-4): ")
        if choice == "1":
            display_menu()
        elif choice == "2":
            add_drink()
        elif choice == "3":
            update_status()
        elif choice == "4":
            print("cảm ơn đã sd")
            break
        else:
            print("lựa chọn không hợp lệ")