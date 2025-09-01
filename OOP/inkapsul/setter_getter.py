"""

Геттеры/Сеттеры

"""


# class Person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

#     def get_name(self):
#         return self.name #корсотуп беруу
#
#     def set_name(self,new_name):
#         self.name = new_name #жаныга озгортуп беруу
#
#     def get_age(self):
#         return self.age
#
#     def set_age(self,new_age):
#         self.age = new_age
#
# person = Person("Sanzhar",17)
# print(person.get_name())
# person.set_name("Sakish")
# print(person.get_name())
#
# print(person.get_age())
# person.set_age(18)
# print(person.get_age()


"""
decorator @
"""

# class Person:
#     def __init__(self,name,age):
#         self._name = name
#         self.age = age

#     @property                    #      get ролун аткарат
#     def name(self):              #     бир маалыматты чыгарып берет
#         return self._name        #
#
#     @name.setter                 #      set ролун аткарат
#     def name(self,value):        #     жаны маани берет
#         self._name = value
#
#
# person = Person("Syrga",19)
# print(person.name)
# person.name = "Kevin"
# print(person.name)

#Homework

# class Person:
#     def __init__(self,age):
#         self.age = age
#
#     def set_age(self,new_age):
#         self.age = new_age
#
#     def get_age(self):
#         return f"Менин жаны жашым {self.age}де"
#
# person = Person(51)
# person.set_age(52)
# print(person.get_age())
# print(person.get_age())


class Person:
    def __init__(self,age):
        self.age = age

    @property
    def a_ge(self):
        return self.age

    @a_ge.setter
    def a_ge(self,new_age):
        self.age = new_age

person = Person(51)
print(person.a_ge)
person.a_ge = 52
print(person.a_ge)













