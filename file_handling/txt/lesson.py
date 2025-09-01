"""
        'r' (read) -> открывает файл для чтения. (по умолчанию)
        'w' (write) -> открывает файл на запись. Если файла нет, то будет создан новый файл.
                       Если файл существует, данные в нем будут перезаписаны.
        'x' -> открывает файл на запись. Если файл уже существует, операция будет ошибкой.
        'a' (append) -> открывает файл и дозаписывает в него данные, не стирая предыдущие.
                        Создает новый файл, если он не существует.
        '+' -> Позволяет работать с файлом как для записи так и для чтения
"""


# with open( "help.txt", "w", encoding="utf-8" ) as f:
#     f.write("Helllllp \nI am \nin danger\n maaan ")
from functools import reduce

# try:
#     with open("help.txt", "x", encoding="utf-8" ) as sos:
#         sos.write()
# except Exception:
#     print("Такой файл уже есть")
#
#
# with open("help.txt", "r", encoding="utf-8") as k:
#     print(k.read())
# #
# with open("help.txt", "r", encoding="utf-8") as i:
#     for line in i:
#         print(line.strip())

# with open("help.txt",  "r", encoding="utf-8") as lines:
#     a = lines.readlines()
#     print(len(a))
#
# with open("help.txt", "r", encoding="utf-8") as lines:
#     l = []
#     for i in lines:
#         a = len(i.split())
#         l.append(a)
#     summa = reduce(lambda x,y: x + y, l )
#     print(f'В вашем файле {summa} слов')

# with open("help.txt", "r", encoding="utf-8") as lines:
#     l = []
#     for i in lines:
#         a = len(i)
#         l.append(a)
#     summa = reduce(lambda x,y: x + y, l )
#     print(f'В вашем файле {summa} символов')

# with open("help.txt", 'r+', encoding="utf-8") as red:
#     e = red.readlines()
#     cleaned = [ line.replace("maaan", "Ситуация патовая") for line in e]
#     print(cleaned)
#
# with open("help.txt", 'r+', encoding="utf-8") as red:
#     e = red.readlines()
#     cleaned = [ line.replace("Ситуация патовая", "") for line in e]
#     print(cleaned)
#
# with open("help.txt", 'r+', encoding="utf-8") as red:
#     e = red.readlines()
#     cleaned = [ line.replace("maaan", "") for line in e]
#     print(cleaned)

# with open("fairy.txt", "w", encoding="utf-8") as i:
#     print(i.write("You \nare \nHolly \nMoly \nSholly"))


# with open('fairy.txt', 'r', encoding="utf-8") as utica:
#     content = utica.read()
# with open('help.txt', 'a', encoding="utf-8") as gag:
#     gag.write(content)

with open("help.txt", "r+", encoding="utf-8") as fatal:
    lines = fatal.readlines()
    lines = [ line.strip() for line in lines]
    sorted_lines = sorted(lines)
    text = '\n'.join(sorted_lines)
    print(text)
with open("fatality.txt", "w", encoding="utf-8") as tea:
    tea.write(text)


































