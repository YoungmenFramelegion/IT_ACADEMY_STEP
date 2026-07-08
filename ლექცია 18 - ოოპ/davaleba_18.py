class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __eq__(self, other):
        if isinstance(other, Book):
            return self.title == other.title and self.author == other.author
        return False


class Car:
    def __new__(cls, *args, **kwargs):
        instance = super().__new__(cls)
        return instance

    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    @property
    def brand(self):
        return self._brand

    @brand.setter
    def brand(self, value):
        if not isinstance(value, str):
            raise ValueError("ბრენდი უნდა იყოს ტექსტური ტიპის (str).")
        self._brand = value

    @property
    def model(self):
        return self._model

    @model.setter
    def model(self, value):
        if not isinstance(value, str):
            raise ValueError("მოდელი უნდა იყოს ტექსტური ტიპის (str).")
        self._model = value

    @property
    def year(self):
        return self._year

    @year.setter
    def year(self, value):
        if not isinstance(value, int):
            raise ValueError("წელი უნდა იყოს მთელი რიცხვი (int).")
        if value < 1886:
            raise ValueError("არასწორი წელი.")
        self._year = value


v1 = Vector(2, 3)
v2 = Vector(3, 4)
v3 = v1 + v2
print(v1)
print(v2)
print(v3)

book1 = Book('1984', 'George Orwell')
book2 = Book('1984', 'George Orwell')
book3 = Book('Brave New World', 'Aldous Huxley')
print(book1 == book2)
print(book1 == book3)

car1 = Car("Toyota", "Camry", 2020)
print(car1.brand, car1.model, car1.year)