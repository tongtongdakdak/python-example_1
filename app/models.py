class Item:
    def __init__(self, title, author):
        self.title = title
        self.author = author

class Book(Item):
    def __init__(self, title, author, isbn):
        super().__init__(title, author)
        self.isbn = isbn

    def get_info(self):
        return f"{self.title} | 저자: {self.author} | ISBN: {self.isbn}"