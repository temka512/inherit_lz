class Book:

    def __init__(self, title: str, author: str, year: int):
        self.title: str = title
        self.author: str = author  
        self.year: int = year

    def get_info(self):
        print('Название книги: ', self.title)
        print('Автор: ', self.author)
        print('Год издания: ', self.year)

    def is_actual(self):
        if (2026 - self.year) > 5:
            print('Книга старая')
        else:
            print('Книга ещё актуальна')

class EBook(Book):

    def __init__(self, title, author, year, file_size: float, format: str, available: bool, free: bool):
        super().__init__(title, author, year) 
        self.file_size: float = file_size
        self.format :str = format
        self.available: bool = available
        self.free: bool = free

    def get_info(self):
        super().get_info()
        print('Размер файла: ', self.file_size, 'МБ')
        print('Формат файла: ', self.format)

    def is_available(self):
        if self.available:
            print('Книга в наличии')
        else:
            print('Книга не в наличии')

    def is_free(self):
        if self.free:
            print('Книга бесплатная')
        else:
            print('Книга платная') 
