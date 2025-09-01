# def movies(*a, **k):
#     return a, k
#
# print(movies("We","love","to","watch", Lord_of_the_Rings=2001, Harry_Potter=2002, Game_of_The_Thrones=2003, The_Hunger_Games=2004, ))


#
# def name(x:str,y: int):
#     return x,y
#
# print(name("Sanzhar",18))

# Dict[Union[Any[ ]]]
from typing import Any

def name(**kwargs) -> list[int:Any]:
    return kwargs

print(name(Alina=19,Erbol=16))