class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.get_account_name = account_name
        self.__balance = 0

    @property
    def display_balance(self):
        return self.__balance

    @property
    def get_account_name(self):
        return self.__account_name

    @get_account_name.setter
    def get_account_name(self, new_account_name: str):
        self.__account_name = new_account_name.strip().upper()

    @staticmethod
    def validate_account_number(account_number: str):
        if (account_number.isdigit() and len(account_number) == 10):
            return True
        return False

    @classmethod
    def update_transaction_fee(cls, new_fee):
        cls.transaction_fee = new_fee

    def deposit(self, amount):
        """nạp tiền"""
        if (amount <= 0):
            print("Số tiền giao dịch phải lớn hơn 0")
            return False

        self.__balance += amount
        return True

    def withdraw(self, amount):
        """rút tiền"""
        if (amount <= 0):
            print("Số tiền giao dịch phải lớn hơn 0")
            return False

        total = amount + self.transaction_fee

        if (self.__balance < total):
            print(
                "Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return False

        self.__balance -= total
        return True

    def display_info(self):
        print(f"Tên ngân hàng: {self.bank_name}")
        print(f"Số TK: {self.account_number}")
        print(f"Tên chủ TK: {self.get_account_name}")
        print(f"Số dư hiện tại: {self.display_balance}")
        print(f"Phí giao dịch: {self.transaction_fee:,} VND")


def menu():
    print("""
===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================""")


def main():
    current_account = None
    while True:
        menu()
        user_choice = input("Chọn chức năng (1-6): ")
        match user_choice:
            case "1":
                print("--- MỞ TÀI KHOẢN MỚI ---")

                while True:
                    number_bank_account = input("Nhập số tài khoản 10 chữ số: ")
                    if (not BankAccount.validate_account_number(number_bank_account)):
                        print("Số tài khoản không hợp lệ!")
                        print("Số tài khoản phải gồm đúng 10 chữ số.")
                        continue
                    break

                while True:
                    account_new_name = input("Nhập tên chủ tài khoản: ")
                    if (account_new_name.strip() == ""):
                        print("Tên tài khoản không được để trống")
                        continue
                    break

                current_account = BankAccount(number_bank_account, account_new_name)
                print("Mở tài khoản thành công!")
                print(f"Số tài khoản: {number_bank_account}")
                print(f"Tên chủ tài khoản: {current_account.get_account_name}")
            case "2":
                print("--- THÔNG TIN TÀI KHOẢN ---")

                if (current_account is None):
                    print("Hệ thống chưa có thông tin tài khoản")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                else:
                    current_account.display_info()
            case "3":
                print("--- GIAO DỊCH NẠP / RÚT TIỀN ---")

                if (current_account is None):
                    print("Hệ thống chưa có thông tin tài khoản")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                    continue

                transaction_choice = input("""1. Nạp tiền
2. Rút tiền
Chọn loại giao dịch (1-2): """)
                
                try:
                    amount = int(input("Nhập số tiền giao dịch: "))
                except ValueError:
                    print("Số tiền không hợp lệ")
                    continue

                match transaction_choice:
                    case "1":
                        if (current_account.deposit(amount)):
                            print(f"Nạp tiền thành công: +{amount:,} VND")
                            print(f"Số dư mới: {current_account.display_balance:,} VND")
                    case "2":
                        if (current_account.withdraw(amount)):
                            print(f"Rút tiền thành công: -{amount:,} VND")
                            print(f"Phí giao dịch: {current_account.transaction_fee} VND")
                            print(f"Số dư mới: {current_account.display_balance:,} VND")
                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng chọn (1-2)!")
            case "4":
                print("--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")

                if (current_account is None):
                    print("Hệ thống chưa có thông tin tài khoản")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                    continue

                while True:
                    new_name = input("Nhập tên mới: ")
                    if (account_new_name.strip() == ""):
                        print("Tên tài khoản không được để trống")
                        continue
                    break
                old_name = current_account.get_account_name

                current_account.get_account_name = new_name
                print(
                    f"Cập nhật thành công. Tên mới: {current_account.get_account_name}")
            case "5":
                print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")

                print(
                    f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
                try:
                    new_fee = int(input("Nhập phí giao dịch mới: "))

                    if (new_fee < 0):
                        print("Phí giao dịch không được âm")
                        print(f"Phí giao dịch hiện tại vẫn là {BankAccount.transaction_fee:,} VND")
                        continue

                    BankAccount.update_transaction_fee(new_fee)
                    print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {BankAccount.transaction_fee:,} VND")
                except ValueError:
                    print("Phí giao dịch không hợp lệ")
            case "6":
                print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn (1-6)")


if __name__ == "__main__":
    main()


""" 
(1) Phân tích và thiết kế giải pháp (Bắt buộc)
Thiết kế Class: Liệt kê rõ thuộc tính nào là private, thuộc tính nào dùng @property.
thuộc tính private: __balance, __account_name
thuộc tính @property: display_balance, get_account_name, get_account_name.setter

Phân biệt Method: Giải thích ngắn gọn lý do tại sao validate_account_number dùng @staticmethod và update_transaction_fee dùng @classmethod.

validate_account_number() dùng @staticmethod vì
hàm chỉ kiểm tra dữ liệu đầu vào, không dùng thuộc tính đối tượng self, không dùng thuộc tính lớp cls, chỉ nhận số tk và trả true false

update_transaction_fee dùng @classmethod vì
hàm transaction_fee là thuộc tính của lớp, cần truy cập thông qua lớp cls, khi cập nhật đối tượng BankAccount dùng mức phí mới
"""