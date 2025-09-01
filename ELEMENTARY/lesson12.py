"""
set{} -> Множество(жыйнак)

 • set.isdisjoint(other) - истина, если set и other не имеют общих элементов.
 • set == other - все элементы set принадлежат other, все элементы other принадлежат set.
 • set.issubset(other) или set <= other - все элементы set принадлежат other.
 • set.issuperset(other) или set >= other - аналогично.
 • set.union(other, ...) или set | other | ... - объединение нескольких множеств.
 • set.intersection(other, ...) или set & other & ... - пересечение.
 • set.difference(other, ...) или set - other - ... - множество из всех элементов set, не принадлежащие ни одному из other.
 • set.symmetric_difference(other); set ^ other - множество из элементов, встречающихся в одном множестве, но не встречающиеся в обоих.
 • set.copy() - копия множества.
И операции, непосредственно изменяющие множество:
 • set.update(other, ...); set |= other | ... - объединение.
 • set.intersection_update(other, ...); set &= other & ... - пересечение.
 • set.difference_update(other, ...); set -= other | ... - вычитание.
 • set.symmetric_difference_update(other); set ^= other - множество из элементов, встречающихся в одном множестве, но не встречающиеся в обоих.
 • set.add(elem) - добавляет элемент в множество.
 • set.remove(elem) - удаляет элемент из множества. KeyError, если такого элемента не существует.
 • set.discard(elem) - удаляет элемент, если он находится в множестве.
 • set.pop() - удаляет первый элемент из множества. Так как множества не упорядочены, нельзя точно сказать, какой элемент будет первым.
 • set.clear() - очистка множества.
"""

# a = {1, 2, 5, 4, 3, 4, 4, 6, 4, 4, 4, "Asan"}
# b = list(a)
# print(b[0])

# a = {
#     'a':1,
#     'b':1
# }
#
# b = {
#     1,2,3,4,5,1
# }
# print(a)
# print(b)

# fruits = {"alma","banan", "ananas"}
# a = {1, 2, 3, 4, 5, 6}
# # fruits.add("oruk")
# # fruits.pop()
# print(fruits.union(a))
# print(fruits)


a = {1, 2, 3}
b = {3, 4, 5}
# d = a | b   # =union()
# d = a & b  # =intersection()
# d = a ^ b # =symmetric_difference()
# print(a.symmetric_difference(b))
# print(a.discard(9)) #отличается от remove, тем что выводит None при вводе несущетсвуещего элемента а не ошибку KeyError;
# print(a.remove(9))


# a = {'Asan','Katya','Zhyldyz','Turganbek','Malika','Sanzhar','Erbol'}
# b = {'sooronbek','Erbol','Sharshenbek','Atai','Nurbolot','Zhyldyz'}
# d = a | b
# print(d)
# print(a.union(b))