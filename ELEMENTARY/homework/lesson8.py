# while True:
#     password = input("Введите ваш пароль: ")
#     if len(password) < 8:
#         print("Короткий!")
#         continue
#     elif password.isalpha():
    #     print("Ошибка")
    # elif password.isdigit():
    #     print("Ошибка")
    # elif password.isalnum():
    #     print("Нету символов")
    #     continue
    # elif "123" in password or "abs" in password:
    #     print("Нельзя повторять!")
    # else:
    #     print("Надёжный пароль")
    # break


# k = "24350eosdfgkojdf!!!"
# print(len(k))


X = int(input("Введите число: "))
Y = int(input("Введите желаемую сумму:  "))
P = int(input("Процент(до 100%): "))

day_1 = 1
while X <= Y:
    if type(X) == float:
        X += X*(P/100)
        round(X * 100)//100
        continue
    else:
        X += X * (P / 100)
    day_1 += 1

print(f'Через {day_1} ваш вклад составит {X}')











