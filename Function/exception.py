"""
try: -> код который может вызвать ошибку
except: -> исключение ошибки(выполнение указанного исключения)
else: ->выполняется если ошибки нет
finally: -> код который выполняется всегда

"""



# try:
#     print(2 + " выад ")
# except ZeroDivisionError:
#     print("Не определенно")
# except TypeError:
#     print('Выберите нормальный вид')
# else:
#     print('Вы правильно сделали)')
# finally:
#     print('Удачного дня! ')

# def func(x,y):
#     try:
#         return x // y
#     except Exception as e:
#         return 'Error',e
# print(func(18,0))
#
# name = input('Write your name:')
# try:
#     while True:
#         if name == 'Asan' :
#             print('Done')
#             continue
#         else:
#             print('Error')
#             continue
# except KeyboardInterrupt:
#     print('Произошла ручная остановка')



# def func(x,y):
#     try:
#         while True:
#             print( x, y)
#     except KeyboardInterrupt:
#         return "Произошла ручная остановка"
# n = 360
# m = 454
# print(func(n,m))

# Homework

# 1
# a = [1,2,3,4,5]
# try:
#     # print("Sanzhar"+123)
#     # print(a[6])
#     print(s)
# except TypeError:
#     print( "Разные типы данных!" )
# except IndexError:
#     print("Элемент под таким индексом отсутствует")
# except NameError:
#     print("Нету такого объекта")
#
# # 2
# at = 10
# b = 15
# wo = 20

# try:
#     for e in range(-at,at):
#         print(wo/e)
#     if at > '5':
#         print("at>5")
# except TypeError:
#     print("Разные типы данных!")
# except ZeroDivisionError:
#     print("Не делится на ноль!")
#
# # 3
# try:
#     Ist =[]
#     for i in range(10):
#         Ist.append(i)
#
#     a = list(reversed(Ist))
#     sls_obj = slice('0','8')
#     print(a[sls_obj])
# except TypeError:
#     print("Индексы slice должны быть типом integer")

# 4
# try:
#     a = (0)
#     b = (1,)
#     numbers = []
#     while b > a:
#         numbers += b
#         b += 1
# except TypeError:
#     print("Два разных типа данных!")


# 5
# try:
#     dict_ = {'name':'john','lastname':'Snow', 12:'age'}
#     for x in dict_.keys():
#         x + 'abc'
# except TypeError:
#     print("Два разных типа данных!")


# def func():
#     while True:
#         try:
#             bank = int(input("Введите сумму, которую хотите снять:"))
#             capacity = [500, 1000, 2000, 5000]
#             if bank in capacity:
#                 print(f'Вы успешно сняли {bank} сом')
#             else:
#                 print('Вы не можете снять такую сумму')
#         except ValueError:
#             print(f'Произошла ошибка ')
#
#             while True:
#                 t = input("Продолжить(Yes) или выйти(No):")
#                 if t == 'Yes':
#                     break
#                 elif t == 'No':
#                     exit()
#                 else:
#                     print('Неправильный ввод')
# func()

# def func():
#     while True:
#         try:
#             san1 = int(input('Введите число: '))
#             san2 = int(input('Введите число: '))
#             opt = input(' Выберите операцию(+,-,*,/): ')
#             if opt == "+":
#                 print( san1 + san2)
#             elif opt == "-":
#                 print( san1 + san2)
#             elif opt == "*":
#                 print( san1 * san2)
#             elif opt == "/":
#                 print( san1 / san2)
#             else:
#                 print( " Неправильная операция")
#         except ZeroDivisionError:
#             return " На ноль делить нельзя "
#         except ValueError:
#             print( "Буквы запрещается вводить")
# 
# func()



