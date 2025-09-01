"""

аннотация

"""



# def info(name: str, age: int) -> tuple:
#     """
#     Биздин функция .... озуно камтыш крк
#     :param name: Жалан адамдардын атынан туруш крк
#     :param age: Ошол адамдын жашы болушу крк сандардан
#     :return: Функцияны чакырып адамдын атын,жашын билуу
#     """
#     return name, age
#
# print(info())

#
# def parol(p:str) -> tuple:
#     """
#
#     :param p: Пароль должен состоять не менее 8 знаков: букв,цифр и символов
#     :return: Вывести надёжный пароль
#
#     """
#     return p
# while True:
#     p = input("Введите ваш пароль: ")
#     letter = any(c.isalpha() for c in p)
#     digit = any(c.isdigit() for c in p)
#     if len(p) < 8:
#         print("Короткий!")
#         continue
#     if not letter:
#         print("Нету букв!")
#         continue
#     if not digit:
#         print("Нету цифр!")
#         continue
#     if p.isalpha() or p.isdigit():
#         print("Пароль должен содержать и цифры, и буквы")
#         continue
#     if p.isalnum():
#         print("Нету символов")
#         continue
#     if "123" in p or "abs" in p:
#         print("Нельзя повторять!")
#         continue
#     print("Надёжный пароль")
#     break
# print(f'Ваш пароль успешно сохранён: {parol(p)}')

# def t(name:str,salary:str): -> tuple:
#     """
#
#     :param name: Имя человека
#     :param salary: Зарплата человека
#     :return: Должен вывести имя и зарплату человека
#
#     """
#     return name, salary
# i = "Sanzhar"
# m = 5000
# print(f'Ваше имя и зарплата {t(i,m)}')
# #  koshuu
#
# def koshuu(x:int,y:int) -> tuple:
#     """
#
#     :param x: Кошулуучу
#     :param y: Кошуучу
#     :return: Сумма
#     """
#     return x + y
# num = int(input("Введите число: "))
# num2 = int(input("Введите число: "))

# print(koshuu(num, num2))

# kemituu
# def kemituu(z: int,t: int) -> tuple:
#
#     """
#     :param z: Кемуучу
#     :param t: Кемитуучу
#     :return: Айырма
#     """
#     return z - t
#
# san = int(input("Сан корсот: "))
# san2 = int(input("Сан корсот: "))
#
# print(kemituu(san,san2))

# boluu
# def boluu(dig:int,dig2:int) -> tuple:
#     """
#
#     :param dig: Болунуучу
#     :param dig2: Болуучу
#     :return: Тийинди
#     """
#     return dig + dig2
#
# san3 = int(input("Число:"))
# san4 = int(input("Второе число:"))
#
# print(boluu(san3,san4))

# koboituu
# def koboituu(p:int, e:int) -> tuple:
#     """
#
#     :param p: кобойтулуучу
#     :param e: кобойтуучу
#     :return: кобойтунду
#     """
#     return p * e
#
# san5 = int(input("San korsot:"))
# san6 = int(input("San korsot:"))
#
# print(koboituu(san5,san6))

# modul
# def modul(c:int, v:int) -> tuple:
#     """
#
#     :param c: болунуучу
#     :param v: болуучу
#     :return: калдык
#     """
#     return c % v
#
# san7 = int(input("San korsot:"))
# san8 = int(input("San korsot:"))
#
# print(modul())





