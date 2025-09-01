class Point:
    def __init__(self,x=0,y=0):
        self.__x = x
        self.__y = y
    def set_cord(self,a,b):
        self.__x = a
        self.__y = b
    def get_cord(self):
        return self.__x,self.__y

pt = Point(1,2)
pt.set_cord(10,20)
print(pt.get_cord())












