class Book:
    def __init__(self, pages, time_per_page, pictures):
        self.pages = pages  # колво страниц
        self.time_per_page = time_per_page  # время чтения страницы
        self.pictures = pictures  # колво картинок

    def reading_time(self):
        return self.pages * self.time_per_page  # время чтения  книги

class Encyclopedia(Book):
    def __init__(self, pages, time_per_page, pictures, articles):
        super().__init__(pages, time_per_page, pictures)
        self.articles = articles  # колво статей

    def __gt__(self, other):
        if type(self) is type(other):
            return self.articles > other.articles
        else:
            return NotImplemented

class PhoneDirectory(Book):
    def __init__(self, pages, time_per_page, pictures, numbers):
        super().__init__(pages, time_per_page, pictures)
        self.numbers = numbers  # колво номеров

    def process_data(self):
        return self.numbers / self.pages  # колво номеров на страницу


book1 = Encyclopedia(200, 2, 50, 1000)
book2 = Encyclopedia(300, 3, 80, 1500)

book3 = PhoneDirectory(100, 1, 20, 2000)
book4 = PhoneDirectory(150, 2, 30, 3000)


print("Проверка перегрузки оператора")
print(book2 > book1)


print("Проверка метода 1 (время чтения книги)")
print(book1.reading_time())

print("Проверка метода 2 (количество номеров на страницу)")
print(book3.process_data())
