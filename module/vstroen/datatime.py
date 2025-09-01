"""
Убакыт мн иштоо
datetime -> Дата мн убакыттын комбинациясы
date -> Датaнын озун чыгарат (жыл-ай-kун)
time -> Убакыт(саат-минута-жб.)
timedelta -> Эки убакыттын же датанын айырмасын
timezone -> Часовой пояс

"""
import datetime
from datetime import timezone, timedelta
from time import strftime
#
# today = datetime.date.today()
# print(today)
#
# birth =  datetime.date(2008,5,20)
# print(birth)
#
#
# start = datetime.date(2025,8,1)
# end = datetime.date(2025,8,4)
# delta = end - start
# print(delta)

# now = datetime.datetime.now()
# kiyin = now + timedelta(days=5)
# murun = now - timedelta(days=5)
# print(kiyin)
# print(murun)

# now = datetime.datetime.now()
# ozgoruu = now.strftime('%Y.%m.%d')
# print(ozgoruu)

"""
%Y -> полный год(2025)
%y -> акыркы эки саны(25)
%m -> айдын сан турундо жаылышы(01-31)
%d -> айдын кундорун(01-31)
%H -> саат (24ч)
%I -> саат (12ч)
%M -> минута
%S -> Секунда
%A -> Полное название дня недели (ВТОРНИК)
%a -> укороченный вариант дня недели(Вт)
%B -> Полное название месяца (ЯНВАРЬ)
%b -> Укороченный вариант месяца(Янв)
"""



# now = datetime.datetime.now()
# birth = datetime.datetime(2008,5,20)
# birthday = datetime.datetime(2026,5,20)
# past = now - birth
# future = birthday - now
# print(f'Сиздин жашаганынызга {past} болду \nКийинки туулган кунунузго {future} калды')

# jash = input("Введите дату рождения(в формате гг-мм-дд):")
# jsh = datetime.datetime.strptime( jash, "%Y.%m.%d").date()
# def age(x=jash):
#     today = datetime.date.today()
#     result = (today - jsh).days
#     years = result // 365
#     print(f'Вам {years} лет')
# age()

# a = input("Введите первую дату(формат:2025.05.25): ")
# b = input("Введите вторую дату: ")
# a1 = datetime.datetime.strptime(a, "%Y.%m.%d")
# b1 = datetime.datetime.strptime(b, "%Y.%m.%d")
# def func():
#     if a1 > b1:
#         print("Раньше:",b1)
#     elif a1 == b1:
#         print("Даты равны")
#     elif b1 > a1:
#         print("Раньше:",a1)
#
# func()

# first = input("Введите превую дату(формат:2023.03.23):")
# second = input("Введите вторую дату(формат:2023.03.23): ")
# def func(d1,d2):
#     fs = datetime.datetime.strptime(first, "%Y.%m.%d")
#     sc = datetime.datetime.strptime(second, "%Y.%m.%d")
#     if fs > sc:
#         rs1 = (fs - sc).days
#         print(f'Разница: {rs1} дней')
#     elif sc > sc:
#         rs2 = (sc - fs).days
#         print(f'Разница: {rs2} дней')
#     elif sc == fs:
#         print("Разница 0 дней")
#
#
# func(first, second)

# now = datetime.datetime.now()
# monday = datetime.datetime(2025,8,11)
# next_monday = (monday - now).days
# print(f'Следующий понедельник будет через {next_monday} дней')

#
# m1 = datetime.datetime(2025,9, 1)
# m2 = datetime.datetime(2025, 9,8)
# m3 = datetime.datetime(2025,9,15)
# m4 = datetime.datetime(2025,9,22)
# m5 = datetime.datetime(2025,9,29)
# september = [m1,m2,m3,m4,m5]
# print([date.strftime("%Y-%m-%d") for date in september])

# def birth():
#     now = datetime.datetime.now().strftime("%Y.%m.%d")
#     mother = datetime.datetime(2026,4,14)
#     ramazan = datetime.datetime(2025,8,6)
#     sister = datetime.datetime(2025,9,9)
#     bt = [mother,ramazan,sister]
#     birthdays = [date.strftime("%Y.%m.%d") for date in bt]
#     if now in birthdays:
#         print(f'Ceгодня чьё-то день рождение: {now} ')
#
#
# birth()



















