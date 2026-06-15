

class BistroTable:
    _vat_rate = 0.08

    def __init__(self, table_id, capacity):
        self.__table_id = table_id
        self.capacity = capacity
        self.__current_bill = 0

    @property
    def table_id(self):
        return self.__table_id

    @property
    def current_bill(self):
        return self.__current_bill

    @property
    def status(self):
        return "Đang trống" if self.__current_bill == 0 else "Có khách"

    @property
    def total_payment(self):
        return self.__current_bill * (1 + BistroTable._vat_rate)

    def order_dish(self, amount):
        self.__current_bill += amount

    def cancel_dish(self, amount):
        if amount > self.__current_bill:
            raise ValueError(
                "Lỗi: Số tiền giảm trừ vượt quá giá trị hóa đơn hiện tại!")
        self.__current_bill -= amount

    def checkout(self):
        total = self.total_payment
        self.__current_bill = 0
        return total

    @classmethod
    def update_vat(cls, rate):
        cls._vat_rate = rate

    @staticmethod
    def validate_table_id(table_id):
        table_id = table_id.strip().upper()
        return table_id if table_id.startswith("TB") and len(table_id) >= 3 else None


def find_table(records, table_id):
    for table in records:
        if table.table_id == table_id:
            return table
    return None


def main():
    table_records = [
        BistroTable("TB01", 4),
        BistroTable("TB02", 2),
        BistroTable("TB03", 8)
    ]

    while True:
        print("\n===== HỆ THỐNG ĐIỀU PHỐI BÀN ĂN =====")
        print("1. Hiển thị bàn")
        print("2. Gọi món")
        print("3. Hủy món")
        print("4. Cập nhật VAT")
        print("5. Thanh toán")
        print("6. Thoát")

        choice = input("Chọn chức năng: ").strip()

        if choice == "1":
            for i, table in enumerate(table_records, start=1):
                print(f"{i}. {table.table_id} | {table.capacity} người | "
                      f"{table.current_bill:,.0f}đ | {table.status}")

        elif choice in ["2", "3", "5"]:
            table_id = BistroTable.validate_table_id(input("Nhập mã bàn: "))
            if not table_id:
                print("Mã bàn không hợp lệ!")
                continue

            table = find_table(table_records, table_id)
            if not table:
                print("Không tìm thấy bàn!")
                continue

            if choice == "2":
                try:
                    amount = int(input("Nhập tiền món ăn: "))
                    if amount <= 0:
                        raise ValueError
                    table.order_dish(amount)
                    print("Gọi món thành công!")
                except:
                    print("Vui lòng nhập số tiền là một số nguyên dương!")

            elif choice == "3":
                try:
                    amount = int(input("Nhập tiền giảm trừ: "))
                    if amount <= 0:
                        raise ValueError
                    table.cancel_dish(amount)
                    print("Giảm trừ thành công!")
                except ValueError as e:
                    print(e)

            else:
                if table.current_bill == 0:
                    print(
                        "Lỗi: Bàn này hiện đang trống, không có hóa đơn để thanh toán!")
                    continue

                print(f"Tạm tính: {table.current_bill:,.0f}đ")
                print(f"VAT: {BistroTable._vat_rate:.0%}")
                print(f"Thanh toán: {table.total_payment:,.0f}đ")
                table.checkout()
                print("Thanh toán thành công!")

        elif choice == "4":
            try:
                vat = float(input("Nhập VAT mới: "))
                if not 0 <= vat <= 0.2:
                    raise ValueError
                BistroTable.update_vat(vat)
                print("Cập nhật VAT thành công!")
            except:
                print("Tỷ lệ thuế không hợp lệ!")

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()
