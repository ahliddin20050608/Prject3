class BankAccount:

    def __init__(self, boshlangich_balanc = 0):
        self.balance = boshlangich_balanc

    def deposit(self,amount):
        print(f"Balansda {self.balance} so'm pul bor.")
        if amount > 0:
            self.balance += amount
            print(f"{amount} so'm qo'shildi. Jami balans: {self.balance} so'm")
        else:
            print("Error, manfiy summa kiritib bolmaydi. Qaytadan urining (try again)") 

    def withdraw(self, amount):
        if amount > self.balance:
            print("Balansda yetarli pul yoq ekkan.")
        elif amount <= 0:
            print("Yechib olinadigan pul musbat bolishi kerak.")
        else:
            self.balance -= amount
            print(f"{amount} so'm pul yechib olindi. Jami qoldi {self.balance} so'm")

    
    def get_balance(self):
        return f"Hisobda qolgan pul {self.balance} so'm"
    


shot = BankAccount(100_000)
shot.deposit(50_000)
shot.withdraw(30_000)
shot.get_balance()