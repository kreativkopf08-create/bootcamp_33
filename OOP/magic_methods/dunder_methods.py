# __init__
# class Person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
# p = Person("Sanzhar", 17)
# print(p.name)

# __str__

# class Person:
#     def __init__(self,name):
#         self.name = name
#     def __str__(self):
#         return f'Человек {self.name}'
#
# p = Person('Sanzhar')
# print(p)

# __int__

# class Temperature:
#     def __init__(self,celsius):
#         self.celsius = celsius
#     def __int__(self):
#         return int(self.celsius)
#
# t = Temperature(36.6)
# print(int(t))

# __float__

# class Sat:
#     def __init__(self,score):
#         self.score = score
#     def __float__(self):
#         return float(self.score)
#
# s = Sat(124.323)
# print(float(s))

# __bool__

# class Box:
#     def __init__(self,items):
#         self.items = items
#     def __bool__(self):
#         return len(self.items) > 0
#
# b1 = Box([])
# b2 = Box([1,2,3])
#
# print(bool(b1))
# print(bool(b2))

class Book:
    def __init__(self,name,author):
        self.name = name
        self.author = author
    def __str__(self):
        return f'Автор {self.author} китеби {self.name}'

s = Book("Айтматов","Саманчынын жолу")