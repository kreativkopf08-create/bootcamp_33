"""
ООП - обьектно ориентированное программирование:
Инкапсуляция
Абстракция
Полиморфизм
Наследование

"""
'CamelCase'

# class Adam:
#         # Инициализация(конструкция) магический метод
#     def __init__(self,name:str ,age:int):  #Атрибуттар
#         self.name = name
#         self.age = age
#         self.year = None

#     def info(self):
#         return f'{self.name}\n{self.age}\n{self.year} '
#
#     def change_name(self,new_name):
#         self.name = new_name
#
#     def set_years(self,bildim):
#         self.year = bildim
#
# adam = Adam('Erbol',15)
# adam.change_name('Elya')
# adam.set_years(2025)
# print(adam.info())

#Hommework

# class Person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#
#     def introduce(self):
#         return f'Меня зовут {self.name},мне {self.age} лет'
#
# per = Person("Санжар", 17)
# print(per.introduce())

# class Car():
#     def __init__(self,brand,model,year=None):
#         self.brand = brand
#         self.model = model
#         self.year = year
#
#     def start_engine(self):
#         return f'Двигатель {self.brand} {self.model} запущен.'
#
# race = Car('Toyota','Camry')
# print(race.start_engine())

# class BankAccount():
#     def __init__(self,owner,balance=0):
#         self.owner = owner
#         self.balance = balance
#     def deposit(self,amount):
#         self.balance += amount
#         print(f'Вы пополнили баланс на {amount},нынешний баланс {self.balance}')
#
#     def withdraw(self,amount):
#         if amount > self.balance:
#             print("Недостаточно средств для снятия")
#         else:
#             self.balance -= amount
#             print(f'Вы сняли {amount}, нынешний баланс составляет {self.balance}')
#
#     def check_balance(self):
#         print(f'Баланс {self.owner} : {self.balance}')

# ac = BankAccount("Sanzhar")
# ac.deposit(1000)
# ac.withdraw(800)
# ac.withdraw(300)
# ac.check_balance()
#
# class Dog:
#     def __init__(self,name,breed,energy=100):
#         self.name = name
#         self.breed = breed
#         self.energy = energy
#
#     def bark(self,aura=10):
#         self.energy -= aura
#         print(f'Энергия уменьшилась {self.energy}')
#
#     def sleep(self):
#         self.energy = 100
#         print(f'Энергия восстановилась {self.energy}')
#
#     def play(self,aura=20):
#         if aura > self.energy:
#             print(f'Не хватает энергии для игры')
#         else:
#             self.energy -= aura
#             print(f'Энергия уменьшилась на 20 энергий, {self.energy}')
#
# game = Dog("Layka","Labrador")
# game.bark()
# game.sleep()
# game.play()
