class Dog:
    def __init__(self,name):
        self.name = name
    def info(self):
        return f'Мен {self.name}, Мен гав-гав деп уром'

d = Dog('Layka')
print(d.info())

class Cat(Dog):
    def info(self):
        return f'Мен {self.name}, Мен мяу-мяу деп мяолойм'

c = Cat('Myity')
print(c.info())

