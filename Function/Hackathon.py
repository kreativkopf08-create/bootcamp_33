import json

books = [
    {'Название': '1984',
     'Автор': 'Джордж Оруэлл',
     'Год': 1949
     },
    {'Название': 'Убить пересмешника',
     'Автор': 'Харпер Ли',
     'Год': 1960
     },
    {'Название': 'Франкенштейн',
     'Автор': 'Мэри Шэли',
     'Год': 1918
     },
]



while True:
    menu = input("Добро пожаловать в библиотеку!\nА1 - Добавить книгу \nА2 - Удалить книгу \nA3 - Искать книгу \nA4 - Показать библиотеку \nВыберите что хотите сделать:  ")
    if menu == "A1":
        def add_book():
            name = input("Напиши название книги:")
            author = input("Автор книги: ")
            year = input("Год выпуска: ")
            new_book = {'Название': name, 'Автор': author, 'Год': year}
            with open("library.json", "r", encoding="utf-8") as it:
                books = json.load(it)
                books.append(new_book)
            with open("library.json", "w+", encoding="utf-8") as file:
                json.dump(books, file, ensure_ascii=False, indent=2)
            with open("library.json", "r", encoding="utf-8") as ta:
                get_books = json.dumps(books,ensure_ascii=False, indent=2)
            print(f'Ваша книга успешно добавлена!')
            print(get_books)



        add_book()


    elif menu == "A2":
        def remove_book():
            remove = input("Введите название книги для удаления: ")
            with open("library.json", "r", encoding="utf-8") as df:
                    books = json.load(df)
            for i in books:
                if i['Название'] == remove:
                    books.remove(i)
                    with open("library.json", "w+", encoding="utf-8") as fi:
                        json.dump(books, fi, ensure_ascii=False, indent=2)
                        print(f'Книга {remove} была успешно удалена ')
                        with open("library.json", "r", encoding="utf-8") as ki:
                            get_book_s = json.dumps(books, ensure_ascii=False, indent=2)
                            print(get_book_s)
                        break
            else:
                print("Такой книги нет")



        remove_book()


    elif menu == "A3":
        def search_book():
            search = input("Напиши название или автора книги:")
            with open("library.json", "r", encoding="utf-8") as ur:
                    books = json.load(ur)
            for s in books:
                if s['Название'] == search :
                    print(f'Книгa {search} успешно найдена!\n{s} ')
                    break
                elif s['Автор'] == search:
                    print(f'Книгa автора "{search}" успешно найдена!\n{s}')
                    break
            else:
                print('Книга не найдена')


        search_book()

    elif menu == "A4":
        def get_library():
            with open("library.json", "r", encoding="utf-8") as fi:
                    books = json.load(fi)
            with open("library.json", "r", encoding="utf-8") as ta:
                    get_libr = json.dumps(books,ensure_ascii=False, indent=2)
            print(f'Наша библиотека:')
            print(get_libr)


        get_library()

    else:
        print("Неправильная операция! Выберите одну из операций(A1,A2,A3,A4)")


    while True:
        ulantuu = input("Хотите продолжить? (Yes|No)")
        if ulantuu == "Yes":
            break
        elif ulantuu =="No":
            print('До свидания! Желаем вам хорошего дня :) ')
            exit()
        else:
            print("Напишите Yes или No")




