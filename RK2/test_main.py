import unittest

from main import (Book, Chapter, ChapterBook, get_many_to_many,
                  get_one_to_many, task_d1, task_d2, task_d3)


class TestTasks(unittest.TestCase):

    def setUp(self):
        self.books = [
            Book(1, "Букварь"),
            Book(2, "Атлас")
        ]
        self.chapters = [
            Chapter(1, "Введение", 10, 1),
            Chapter(2, "Азбука", 15, 1),
            Chapter(3, "Реки", 40, 2)
        ]
        self.chapters_books = [
            ChapterBook(1, 1),
            ChapterBook(2, 1),
            ChapterBook(3, 2),
            ChapterBook(3, 1)
        ]

    def test_task_d1(self):
        one_to_many = get_one_to_many(self.books, self.chapters)
        expected = [("Введение", "Букварь"), ("Реки", "Атлас")]
        self.assertEqual(task_d1(one_to_many), expected)

    def test_task_d2(self):
        one_to_many = get_one_to_many(self.books, self.chapters)
        expected = [["Букварь", 12.5], ["Атлас", 40.0]]
        self.assertEqual(task_d2(one_to_many), expected)

    def test_task_d3(self):
        many_to_many = get_many_to_many(
            self.books, self.chapters, self.chapters_books)
        expected = {"Букварь": ["Введение", "Азбука", "Реки"]}
        self.assertEqual(task_d3(self.books, many_to_many), expected)


if __name__ == '__main__':
    unittest.main()
