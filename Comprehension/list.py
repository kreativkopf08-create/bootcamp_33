"""
List Comprehension

[выражение for val in коллекция]

"""

# a = [ i%4 for i in range(1,15)]
# print(a)
#
# b = [ i*5 for i in 'hello']
# print(b)

# nums = [ 1, 2, 3, 4 ,5 ,6 ,7 , 8 , 9 , 10]
#
# my_list = []
# for n in nums:
#     my_list.append(n)
# print(my_list)

# my_list = [n for n in nums]
# print(my_list)

# my_list = [n*n for n in nums]
# print(my_list)

nums = [ 1, 2, 3, 4 ,5 ,6 ,7 , 8 , 9 , 10]
# my_list = []
# for n in nums:
#     if n%2 == 0:
#         my_list.append(n)
# print(my_list)

my_list = [ n for n in nums if n%2 == 0]
print( my_list)






