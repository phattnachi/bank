class BankAccount:
    def __init__(self, owner):
        self.owner = owner
        self.__balance = 0

    def deposit(self, amount):
        if amount >0:
            self.__balance += amount
            print(f'ฝากสำเร็จ: {amount} บาท')
        else:
            print('ยอดเงินต้องมากกว่า 0')

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
                self.__balance -= amount
                print(f'ถอนเงินสำเร็จ: {amount} บาท')
        else:
                print(f'ถอนไม่สำเร็จ ! (ยอดเงินไม่เพียงพอ: {amount})')

    def transfer(self, target_accout, amount):
         if amount <= 0:
            print('จำนวนเงินต้องมากกว่า 0')
            return
         if amount > self.__balance:
            print('โอนเงินไม่สำเร็จ! ยอดเงินไม่เพียงพอ')
            return

         self.__balance -= amount
         target_accout.__balance += amount
         print(f'โอนเงิน {amount} บาท จาก {self.owner} ไป {target_accout.owner} สำเร็จ')

    def check_balance(self):
        return self.__balance
    
    # ================= ATM MENU =================
if __name__ == "__main__":
    acc1 = BankAccount("A")
    acc2 = BankAccount("B")

    while True:
        print("\n===== ATM MENU =====")
        print("1. ฝากเงิน")
        print("2. ถอนเงิน")
        print("3. โอนเงิน")
        print("4. เช็คยอดเงิน")
        print("5. ออก")

        choice = input("เลือกเมนู: ")

        if choice == "1":
            amount = int(input("จำนวนเงินที่ต้องฝาก: "))
            acc1.deposit(amount)

        elif choice == "2":
            amount = int(input("จำนวนเงินที่ถอน: "))
            acc1.withdraw(amount)

        elif choice == "3":
            amount = int(input("จำนวนเงินที่โอน: "))
            acc1.transfer(acc2, amount)

        elif choice == "4":
            print(f"ยอดเงินคงเหลือ: {acc1.check_balance()} บาท")

        elif choice == "5":
            print("ขอบคุณที่ใช้บริการ ATM")
            break

        else:
            print("เลือกเมนูไม่ถูกต้อง")