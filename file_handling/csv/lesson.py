"""
csv - Таблицуу файлдар менен иштоо
Comma-Separated Values

"""
import csv

# data = [
#     ['name','age','city'],
#     ['Sanzhar','18','Africa']
# ]
# with open('info.csv','w',encoding='utf-8', newline='') as file:
#     new_writer = csv.writer(file)
#     new_writer.writerows(data)

# info_table = [
#     {'name':'Santina','age':18,'city':'Thailand'},
#     {'name':'Simpapulka','age':19,'city':'Barbyland'}
# ]
# with open('barby.csv','w',encoding='utf-8', newline='') as file:
#     fieldnames = ['name','age','city']
#     writer = csv.DictWriter(file, fieldnames=fieldnames)
#
#
#     writer.writeheader()
#     writer.writerows(info_table)

# with open('barby.csv','r',encoding='utf-8') as file:
#     for i in file:
#         print(i.strip().split(','))

# with open('barby.csv','r',  encoding='utf-8') as file:
#     reader = csv.reader(file)
#     for i in reader:
#         print(i)

# Homework

data = [
    ['name','age','city','hobby'],
    ['Sanzhar',17,'San Diego','math'],
    ['Emma',28,'New York','painting'],
    ['Liam', 32,'LA','hiking'],
    ['Olivia',12,'Chikago','reading'],
    ['Noah',30,'Houston','cycling'],
    ['Ava',16,'Phoenix','photography'],
    ['Ethan',35,'San Antionio','playing guitar'],
    ['Isabella',14,'San Diego','dancing'],
    ['Mason',29,'Dallas','cooking'],
    ['Sophia',31,'San Jose','gardeining'],
    ['Logan',26,'Austin','swimming'],
    ['Mia',33,'Dubai','traveling'],
    ['James',40,'St.Peterburg','fishing'],
    ['Charlotte',21,'Columbus','yoga'],
    ['Lopez',38,'Charlotte','running'],
    ['Amelia',8,'New Deli','drawing'],
    ['Elia',15,'Munich','poltics'],
    ['Harpeer',23,'Seattle','writing'],
    ['ALexander',13,'Denver','fashion'],
    ['Abigail',14,'Washington D.C','baking']
]

with open('barby.csv','w',encoding='utf-8',newline='') as f:
    new_writer = csv.writer(f)
    new_writer.writerows(data)
with open('barby.csv','r',encoding='utf-8') as file:
    reader = csv.reader(file)
    for name,age,city,hobby in reader:
        if not age.isdigit():
            print(f'\n\nВзрослые: ')
            continue
        if int(age) >= 18:
            print(name, "- проживает в",city)

with open('barby.csv','r',encoding='utf-8') as file:
    reader = csv.reader(file)
    for name,age,city,hobby in reader:
        if not age.isdigit():
            print(f'\n\nДети: ')
            continue
        if int(age) < 18:
            print(name, "-", age, "год")













