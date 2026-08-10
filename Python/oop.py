# # # class Dog:
# # #     def __init__(self, name, bread, salivate):
# # #         self.name = name
# # #         self.breed = bread
# # #         self.salivate = salivate
# # #
# # #     def bark(self):
# # #         print(f"{self.name} says woof!")
# # #     def isSalivating(self):
# # #         print(f"{self.name} is salivated! and it is {self.breed}")
# # # class Animal:
# # #     def __init__(self, name):
# # #         self.name = name
# # #     def speak(self):
# # #         return f"{self.name} makes a sound"
# # #
# # # class Cat(Animal):
# # #     def speak(self):
# # #         return f"{self.name} says meow"
# # #
# # # class Cow(Animal):
# # #     pass
# # #
# # # my_dog = Dog("Rex", "Shepherd", True)
# # # my_dog.bark()
# # # my_dog.isSalivating()
# # # print(my_dog.name)
# # # print(my_dog.breed)
# # #
# # # cat = Cat("Whiskers")
# # # cow = Cow("Bessie")
# # #
# # # print(cat.speak())
# # # print(cow.speak())
# #
# # class BankAccount:
# #     def __init__(self, owner, balance):
# #         self.owner= owner
# #         self.balance = balance
# #
# #     def deposit(self, amount):
# #         self.balance += amount
# #         print(f"Deposited {amount}. New balance: {self.balance}")
# #
# #     def withdraw(self, amount):
# #         if amount > self.balance:
# #             print("insufficient balance")
# #         else:
# #             self.balance -= amount
# #             print(f"withdraw {amount}. New balance: {self.balance}")
# #
# #     def __str__(self):
# #         return f"{self.owner}'s account - balance: {self.balance}"
# #
# # account = BankAccount("Abebe", 100)
# # account.deposit(50)
# # account.withdraw(30)
# # print(account)
# from curses.textpad import rectangle
#
#
# class Shape:
#     def area(self):
#         return 0
#
# class Rectangle(Shape):
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width
#
#     def area(self):
#         return self.length * self.width
#
# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius
#
#     def area(self):
#         return 3.14159 * self.radius ** 2
#
# shapes = [Rectangle(4, 5), Circle(3)]
# for shape in shapes:
#     print(f"{type(shape).__name__} area: {shape.area():.2f}")

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"'{self.title}' by {self.author} - {status}"

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def borrow_book(self, title, member):
        if len(member.books) >=3:
            print (f"{member.name} already has 3 books. Cannot borrow more.")
            return
        for book in self.books:
            if book.title == title and not book.is_borrowed:
                book.is_borrowed = True
                print(f"You borrowed '{title}'")
                return
        print(f"'{title}' is not available")

    def return_book(self, title):
        for book in self.books:
            if book.title == title and book.is_borrowed:
                book.is_borrowed = False
                print(f"You borrowed '{title}'")
                return
            print(f"'{title}' wasn't borrowed from here")
    def list_books(self):
        for book in self.books:
            print(book)

class Member:
    def __init__(self, name):
        self.name = name
        self.books = []
    def __str__(self):
        return f"Member: {self.name} has borrowed {len(self.books)} book(s)"

def main():
    library = Library()
    library.add_book(Book("Dune", "Frank Herbert"))
    library.add_book(Book("1984", "George Orwell"))
    library.add_book(Book("The Hobbit", "J.R.R. Tolkien"))
    library.add_book(Book("Foundation", "Isaac Asimov"))

    member = Member("Anwar")
    library.list_books()
    # print()
    library.borrow_book("Dune")
    library.list_books()
    library.return_book("Dune")
if __name__ == "__main__":
    main()