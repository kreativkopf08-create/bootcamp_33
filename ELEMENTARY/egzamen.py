# Экзамен группы bootcamp_33              """

# Заполните анкету
# student = {
#     'last_name': ' Turdumambetov',
#     'first_name': 'Sanzhar'

# 1

# for i in range(5):
#     cl = int(input('Число учеников: '))
#     if cl > 18:
#         print("Исключаем учеников")
#     elif cl < 18:
#         print('Открываем набор')
#     else:
#         print('Набор закрыт')

# 2

# for bulls in range(0, 11):
#     for cows in range(0, 21):
#         calves = 100 - bulls - cows
#         if calves < 0:
#             continue
#         total = bulls * 10000 + cows * 5000 + calves * 1000
#         if total == 100000:
#             print(bulls, cows, calves)
#             exit()
# print(-1, -1, -1)


# 3
# X = int(input(" Первый день: "))
# Y = int(input(" Ведите км: "))
# den_1 = 1
# while X < Y:
#     X += X * 0.10
#     den_1 += 1
# print( f' На {den_1} день бег составит не менее {Y} км')


# 4
while True:
    password = input("Введите ваш пароль: ")
    letter = any(c.isalpha() for c in password)
    digit = any(c.isdigit() for c in password)
    if len(password) < 8:
        print("Короткий!")
        continue
    if not letter:
        print("Нету букв")
        continue
    if not digit:
        print("Нету цифр")
        continue
    if password.isalpha() and password.isdigit():
        print("Пароль должен содержать и цифры, и буквы")
        continue
    if password.isalnum():
        print("Нету символов")
        continue
    if "123" in password or "abs" in password:
        print("Нельзя повторять!")
        continue
    print("Надёжный пароль")
    break


# 5
# a = int(input("Введите цифру"))
# b = int(input("Введите цифру"))
# c = input("Введите символ +-*// ")
# if c == "+":
#     print(a+b)
# elif c == "-":
#     print(a-b)
# elif c == "*":
#     print(a*b)
# elif c == "//":
#     print(a//b)

# 6

# Есть 8 типа данных:
# integer
# string
# float
# boolean
# list
# tuple
# dictionary
# set









# 7
# popytka = []
# while True:
#     num = int(input("Введи цифру"))
#     popytka.append(num)
#
#     if num == 1:
#         break
# print("Количество попыток", len(popytka))
# print("Введённые цифры", popytka)

# 8
# LIST
# nums = [ 1, 2, 3, 4 ,5 ,6 ,7 , 8 , 9 , 10]
#
# my_list = []
# for n in nums:
#     my_list.append(n)
# print(my_list)

# DICTIONARY
# fav_movie ={
#     'name' : 'Lord of the Rings',
#     'year' : '2001',
#     'director':'Peter Jackson',
#     'character':'Gandalf the Gray'
# }
# print(fav_movie)

# TUPLE
# r = (34, 54, 67)
# u = list(r)
# print(u[0])
# print(u[2])

# SET
# a = {'Asan','Katya','Zhyldyz','Turganbek','Malika','Sanzhar','Erbol'}
# b = {'sooronbek','Erbol','Sharshenbek','Atai','Nurbolot','Zhyldyz'}
# d = a | b
# print(d)



# 9
"""
clear
touch
cd ..
mkdir
pwd
ls
ls -a
cd ".."
rm -rf

"""

# 10

""" while это бесконечный цикл, требует ручного прервания (break)"""

# while True:
#     a = input("Введите имя")
#     if a == "Katya":
#         print("Success")
#         break



# for мы даём определённый диапазон для перебора. Программа превыается атоматом после перебора

# a = "Katya"
# for i in a:
#     print(i)
