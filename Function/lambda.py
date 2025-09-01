"""
lambda анонимная функция
озу чакырылбайт

"""
from functools import reduce

# add = lambda x, y: x + y
# print(add(12,15))

# def my_info(name, age):
#     if name ==  'Asan' :
#         return f' Привет меня зовут {name} {age}'
#
# print(my_info('Asa',20))

# my_info = lambda name, age: f'Приветы меня зовут {name} {age}' if name == 'Asan' else 'Ali'
# print(my_info('Asa',18))

# def func(x):
#     counter = x
#     pusto = []
#     while counter <= 6: #True
#         result = counter + 2
#         pusto.append(f'{counter}  {result}')
#         counter += 2
#     return f'{pusto}'
#
#
# print(func(2))
#
# counter = 2
# func = lambda x: x +2
# while counter <= 6:
#     result = func(counter)
#     print(f'{counter}  {result}')
#     counter += 2

# lambda внутри def(замыкание - closure)
#
# def myfunc(n):
#     return lambda a : a * n
#
# my_doubler = myfunc(2)
#
# print(my_doubler(11))

# homework
# u = lambda x: x*2
# y = int(input('Введите число, которое хотите удвоить: '))
# print(u(y))

# c = lambda n:f'True' if n%2 == 0 else 'False'
# e = int(input("Проверка на чётность: "))
# print(c(e))
#
# d = lambda x,y: x + y
# x1 = int(input('Первое число:'))
# y1 = int(input('Второе число'))
# print(d(x1,y1))

# my_list1 = ['alma','banan','alcha','klubnika', 'limon']
# fruits1 = list(filter(lambda x: x.endswith('a'),my_list1))
# fruits2 = list(filter(lambda x: x.endswith('n'),my_list1))
# print(fruits1)
# print(fruits2)

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 120, 12437, 1237]
# even_numbers = list(filter(lambda x:(x%2==0),numbers))
# print(even_numbers)


# sorted() и lambda
# sorted(iterable, key=lambda x: выражение)
# nums = [ 5, 2, 8, 1, 3]   #сначала чётные
# sorted_nums = sorted(nums, key=lambda x: x%2)
# print(sorted_nums)



# filter() аргументы: функция и список
# my_list = [1, 3, 4, 6, 10, 11, 15, 12, 14]
# new_list = list(filter(lambda x: ( x %2 == 0), my_list)) #True
# print(new_list)

# map() аргументы: функция и список
# current_list = [1, 3, 4, 6, 10, 11, 15, 12, 14]
# new_list1 = list(map(lambda  x: x*2 , current_list))
# print(new_list1)

# reduce() аргументы: функция и список
# входит в состав модуля functools

# current = [ 1, 2, 3, 4, 5, 6, 7, 8,9,10]
# summa = reduce((lambda x, y: x + y), current)
# print(summa)

# 1+2+3+4+5.....


# lambda and list comprehension
# tables = [ lambda x=x: x*10 for x in range(1,11)]
# for table in tables:
#     print(table())


















