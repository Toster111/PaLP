from operator import itemgetter


class Chapter:
    def __init__(self, id, title, number_pages, id_book):
        self.id = id
        self.title = title
        self.number_pages = number_pages
        self.id_book = id_book


class Book:
    def __init__(self, id, name):
        self.id = id
        self.name = name


class ChapterBook:
    def __init__(self, chap_id, book_id):
        self.chap_id = chap_id
        self.book_id = book_id


books = [
    Book(1, "Бандитский Петербург"),
    Book(2, "Улитка на склоне"),
    Book(3, "Норма")
]

chapters = [
    Chapter(1, "Государство в государстве", 50, 1),
    Chapter(2, "Время великой легализации", 50, 1),
    Chapter(3, "Перец", 20, 2),
    Chapter(4, "Перец", 20, 2),
    Chapter(5, "Кандид", 20, 2),
    Chapter(6, "Нормальная жизнь", 15, 3),
    Chapter(7, "Летучка", 15, 3)
]

chapters_books = [
    ChapterBook(1, 1),
    ChapterBook(2, 1),
    ChapterBook(3, 2),
    ChapterBook(4, 2),
    ChapterBook(5, 3),
    ChapterBook(6, 3),

    ChapterBook(3, 1),
    ChapterBook(5, 2),
    ChapterBook(1, 3)
]


def get_one_to_many(books, chapters):
    """Соединение данных один-ко-многим"""
    return [(c.title, c.number_pages, b.name)
            for c in chapters
            for b in books
            if c.id_book == b.id]


def get_many_to_many(books, chapters, chapters_books):
    """Соединение данных многие-ко-многим (книга - глава)"""
    many_to_many_temp = [(b.name, cb.book_id, cb.chap_id)
                         for b in books
                         for cb in chapters_books
                         if b.id == cb.book_id]

    return [(c.title, c.number_pages, book_name)
            for book_name, _, chap_id in many_to_many_temp
            for c in chapters if c.id == chap_id]


def task_d1(one_to_many):
    """Названия глав, в которых есть буква 'е', и книги, в которых они находятся"""
    return [n[::2] for n in filter(lambda i: 'е' in itemgetter(0)(i), one_to_many)]


def task_d2(one_to_many):
    """Книги, отсортированные по среднему количеству страниц в главах"""
    result = []
    for name in set(i[2] for i in one_to_many):
        pages = [k[1] for k in filter(lambda x: x[2] == name, one_to_many)]
        result.append([name, round(sum(pages) / len(pages), 2)])
    return sorted(result, key=itemgetter(1))


def task_d3(books, many_to_many):
    """Книги на букву 'Б' и список глав в них"""
    result = {}
    for b in books:
        if b.name.startswith('Б'):
            result[b.name] = [title for title, _, book_name in many_to_many
                              if book_name == b.name]
    return result


def main():
    one_to_many = get_one_to_many(books, chapters)
    many_to_many = get_many_to_many(books, chapters, chapters_books)

    print("Задание Д1")
    print(task_d1(one_to_many))

    print("Задание Д2")
    print(task_d2(one_to_many))

    print("Задание Д3")
    print(task_d3(books, many_to_many))


if __name__ == '__main__':
    main()
