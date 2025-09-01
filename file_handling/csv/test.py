import csv

import test

# name1 = "Anna"
# name2 = "Victor"
# data_names = [ "Oleg", "Vera"]
#
# with open("data.csv", "w") as file:
#     writer = csv.writer(file)
#     writer.writerow(
#         # [name1,name2]
#         # data_names
#         ("user_name", "user_address")
#     )
#
# user_data = [
#     ["user1", "address1"],
#     ["user2", "address2"],
#     ["user3", "address3"]
# ]
#
# for user in user_data:
#     with open('data.csv','a') as file:
#         writer = csv.writer(file)
#         writer.writerow(
#             user
#         )




# 2 version of it

# user_data = [
#     ("user_name", "user_address"),
#     ["user1", "address1"],
#     ["user2", "address2"],
#     ["user3", "address3"],
# ]
#
# with open("data.csv", "w") as file:
#     writer = csv.writer(file)
#     writer.writerows(
#         user_data
#     )

with open("data.csv", "w") as file:
    writer = csv.writer(file)
    writer.writerow(
        (
            "Цена",
            "Количество",
            "Итого"
        )
    )











































