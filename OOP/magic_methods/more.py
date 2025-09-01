"""
Магические методы:

__init__ -> Объект тузулгондо автоматтыек турдо иштетип берет
__str__ -> Объектти окуй турган формада корсотуу
__len__ -> Узундукту кайтаруу
__add__ -> Кошуу операторун иштетет
__eq__ -> Тендоо(==)
__getitem__ -> индекс аркылуу алуу

"""
from binascii import a2b_qp

""" __len__ возвращает длину"""

# class MyList:
#     def __init__(self,items):
#         self.items = items
#     def __len__(self):
#         return len(self.items)
#
# m1 = MyList([1,2,3])
# print(len(m1))

"""__add__ отвечает оператор +"""
#1 пример
# class Box:
#     def __init__(self,value):
#         self.value = value
#
#     def __add__(self, other):
#         return Box(self.value+other.value)
#
# a = Box(5)
# b = Box(10)
# c = a + b
# print(c.value)

#2 пример
# class Add:
#     def __init__(self,koshuu):
#         self.koshuu = koshuu
#
#     def __add__(self, other):
#         return Add(self.koshuu + other.koshuu)
#
# a1 = Add(100)
# a2 = Add(200)
# a3 = a1 + a2
# print(a3.koshuu)


"""__eq__  отвечает за оператор == """

# class Person:
#     def __init__(self,name,age):
#         self.name, self.age = name,age
#
#     def __eq__(self, other):
#         return self.age == other.age
#
# p1 = Person("Alice",25)
# p2 = Person("Bob",25)
# print(p1 == p2)

"""__getitem"  позволяет обращаться к объекту по индексу """
class MyList:
    def __init__(self,items):
        self.items = items

    def __getitem__(self, item):
        return self.items[item]

m1 = MyList([10,20,30])
print(m1[1])