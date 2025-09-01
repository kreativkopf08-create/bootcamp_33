"""
Public
_ Protected
__ Private

"""


# class Username:
#     def __init__(self,name,surname,password):
#         self.name = name
#         self.__surname = surname
#         self.__password = password
#
#     def check_data(self):
#         return self.__surname
#     def check_password(self):
#         return self.__password
#
#
# u = Username("Sanzhar","Turdumambet", '34567')
# print(u.name,u.check_data(),u.check_password())


class BankAccount:
    def __init__(self,owner):
        self.owner = owner
        self._balance = 0

    def deposit(self,amount):
        self._balance += amount

    def withdraw(self, amount):
        if amount <= self._balance:
            self._balance -= amount
            return f'С вашего баланса снято {amount} сом'
        else:
            return f'Не хватает средств для снятия'

    def get_balance(self):
        return f'Сизин баланс {self._balance}'

acc = BankAccount('Asan')
acc.deposit(1500)
print(acc.withdraw(300))
print(acc.get_balance())





















