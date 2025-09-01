import json

library = [
  {
    "Название": "1984",
    "Автор": "Джордж Оруэлл",
    "Год": 1949
  },
  {
    "Название": "Убить пересмешника",
    "Автор": "Харпер Ли",
    "Год": 1960
  },
  {
    "Название": "Франкенштейн",
    "Автор": "Мэри Шэли",
    "Год": 1918
  },
  {
    "Название": "Мастер и Маргарита",
    "Автор": "Михаил Булгаков",
    "Год": "1967"
  },
{
    "Название": "Преступление и наказание",
    "Автор": "Фёдор Достоевский",
    "Год": "1866"
  },
  {
    "Название": "Властелин колец",
    "Автор": "Р.Р.Толкин",
    "Год": "1954"
  }
]

print(f'\33[91mДобро пожаловать в нашу библиотеку!\33[0m')1V
while True:
    print("Выберите что хотите сделать: \nA1: Добавить книгу \nB1: Удалить книгу \nC1: Искать книгу \nD1: Увидеть библиотеку")
    info_stand = input("Запрос введите в формате- A1, B1, C1, D1 > ")
    if info_stand == "A1":
        name = input("Напиши название книги:")
        author = input("Автор книги: ")
        year = input("Год выпуска: ")
        with open("bibliotheca.json", "r", encoding="utf-8") as ef:
            libra = json.load(ef)
            new_book = {'Название': name, 'Автор': author, 'Год': year}
        if new_book in libra:
        # for cv in library:
        #     if name == cv['Название']  and author == cv['Автор']  and year == cv['Год']:
            print(f'Книга с такими параметрами уже существует в нашей библиотеке,\nвы не можете добавить её снова\n{new_book}')
            break
        else:




            class AddBook:
                def __init__(self, new_books):
                    self.new_books = new_books
                def __str__(self):
                    return f'Книга {self.new_books} успешно добавлена.'
                with open("bibliotheca.json", "r", encoding="utf-8") as q:
                    json.load(q)
                    library.append(new_book)
                with open("bibliotheca.json", "w+", encoding="utf-8") as w:
                    json.dump(library,w,ensure_ascii=False,indent=4)
            pt = AddBook(new_book["Название"])
            print(pt)
            with open("bibliotheca.json", "r", encoding="utf-8"):
                read = json.dumps(library,ensure_ascii=False,indent=4)
            print(read)
            break
    elif info_stand == "B1":
        remove = input("Напишите названия книги для удаления:")
        with open("bibliotheca.json", "r", encoding="utf-8") as df:
            books = json.load(df)
        for i in books:
            if i['Название'] == remove:
                books.remove(i)
                with open("bibliotheca.json", "w+", encoding="utf-8") as fi:
                    json.dump(library, fi, ensure_ascii=False, indent=2)


                class RemoveBook:
                    def __init__(self):
                        self.__name = ""
                    def set_book(self, name):
                        self.__name = name
                    def get_book(self):
                        return self.__name

                at = RemoveBook()
                at.set_book(remove)
                print(f'По вашему запросу, мы удалили книгу {at.get_book()} из нашей библиотеки')
                with open("bibliotheca.json", "r", encoding="utf-8") as ki:
                    get_book_s = json.dumps(library, ensure_ascii=False, indent=2)
                    print(get_book_s)
                break
        else:
            print("Такой книги нет")
    elif info_stand == "C1":
        search = input("Напиши название, автора или год выпуска книги: ")
        with open("bibliotheca.json", "r", encoding="utf-8") as ur:
            books = json.load(ur)
        for s in books:
            # if s['Название'] == search or s['Автор'] == search or s['Год'] == search :
            class SearchTitle:
                def __init__(self,title=None):
                    self.title = title
                    self.author12 = None
                    self.year12 = 0


            class SearchAuthor(SearchTitle):
                def __init__(self):
                    super().__init__(None)

            class SearchYear(SearchTitle):
                def __init__(self):
                    super().__init__(None)

            if s['Название'] == search:
                et = SearchTitle(search)
                print(f'Книгa под названием {et.title} найдена !\n{s} ')
                break
            elif s['Автор'] == search:
                em = SearchAuthor()
                em.author12 = search
                print(f'Книгa автора "{em.author12}" успешно найдена!\n{s}')
                break
            elif s['Год'] == search:
                ep = SearchYear()
                ep.year12 = search
                print(f'Поиск завершен! Книга {ep.year12} года выпуска найдена. \n{s}')
                break
        else:
            print('Книга не найдена')
    elif info_stand == "D1":
        class GetLibrary:
            def __init__(self,show_library):
                self.show_library = show_library
            def __str__(self):
                return self.show_library
        with open("bibliotheca.json", "r", encoding="utf-8") as fi:
            books = json.load(fi)


        kep = GetLibrary('Наша библиотека: ')
        print(kep)
        with open("bibliotheca.json", "r", encoding="utf-8") as ta:
            get_libr = json.dumps(books, ensure_ascii=False, indent=2)
        print(get_libr)

    else:
        print("Неправильная операция! Выберите одну из следующих операций- A1,B1,C1,D1 \nили введите операции через английскую раскладку")

    while True:
        ulantuu = input("Хотите продолжить? (Yes|No)")
        if ulantuu == "Yes" or ulantuu == "yes" or ulantuu == "YES" or ulantuu == "Yess":
            break
        elif ulantuu =="No" or ulantuu == "no" or ulantuu == "NO" or ulantuu == "Noo":
            print('До свидания! Желаем вам хорошего дня :) ')
            exit()
        else:
            print("Напишите Yes или No")