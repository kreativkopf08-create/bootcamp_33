"""
                            Наследование:
                                / \
                    родительский   дочерний

"""

class Ata:
    def __init__(self,name,last_name):
        self.name = name
        self.last_name = last_name
        self.age = None

    def info(self):
        return f'Менин атым {self.name}\nМенин жашым {self.age}'

class Argen(Ata):
    def __init__(self):
        super().__init__("Argen","Mirlanovich")

    def info(self):
        return f'Менин атамдын аты{self.name}, Менин атым{self.name}'



ata = Ata('Mirlan','Erbolov')
ata.age = 56
print(ata.info())
akusya = Argen()
akusya.age = 2
print(akusya.info())




