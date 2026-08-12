# functions
# def is_even(number):
#     if number % 2 == 0:
#         return True
#     else:
#         return False
#
# print(is_even(2))
# print(is_even(3))
# print(is_even(4))
from itertools import product
from operator import inv

from Python.oop import Book


# def calculate_average(numbers):
#     sum = 0
#     for num in numbers:
#         sum += num
#     return sum / len(numbers)
#
# print(f"Average: {calculate_average([1, 2, 3, 4, 5])}")

# def count_vowels(text):
#     counter = 0
#     for char in text:
#         if char in 'aeiou':
#             counter += 1
#     return counter
#
#
# print(count_vowels('hello'))

# def list_even(numbers):
#     listOfEven = []
#     listOfSquare = []
#     for number in numbers:
#         listOfSquare.append(number ** 2)
#         if number % 2 == 0:
#             listOfEven.append(number)
#     return f"Even Numbers: {listOfEven}\nSquares: {listOfSquare}"
#
# print(list_even(numbers = [4, 7, 2, 9, 1, 6]))

# student = {
#     "name" : "Abebe",
#     "age" : 22,
#     "grades" : [80, 75, 90]
# }
# print(student)
# print(student["name"])
# sum = 0
# for grade in student["grades"]:
#     sum += grade
# print(sum/len(student["grades"]))

# class Student(object):
#     def __init__(self, name, age, grades):
#         self.name = name
#         self.age = age
#         self.grades = grades
#     def calculate_grades(self):
#         sum = 0
#         for grade in self.grades:
#             sum += grade
#         return sum/len(self.grades)
#
#     def __str__(self) -> str:
#         return f'{self.name} {self.age} Average: {self.calculate_grades()}'
#
# def main():
#     student = Student('John', 26, [80, 75, 90])
#     print(student)
# if __name__ == '__main__':
#     main()

# import json
#
#
# class Product:
#     def __init__(self, name, price, quantity):
#         self.name = name
#         self.price = price
#         self.quantity = quantity
#
#     def to_dict(self):
#         return {
#             "name": self.name,
#             "price": self.price,
#             "quantity": self.quantity
#         }
#
#     @staticmethod
#     def from_dict(d):
#         return Product(d["name"], d["price"], d["quantity"])
#
#     def __str__(self):
#         return f"{self.name}: {self.price} x {self.quantity}"
#
#
# class Inventory:
#     def __init__(self, filename="inventory.json"):
#         self.filename = filename
#         self.products = self.load()
#
#     def load(self):
#         try:
#             with open(self.filename, "r") as f:
#                 data = json.load(f)
#
#             return [Product.from_dict(d) for d in data]
#
#         except FileNotFoundError:
#             return []
#
#         except json.decoder.JSONDecodeError:
#             return []
#
#     def save(self):
#         with open(self.filename, "w") as f:
#             json.dump(
#                 [p.to_dict() for p in self.products],
#                 f,
#                 indent=4
#             )
#
#     def add_product(self, product):
#         self.products.append(product)
#         self.save()
#
#     def remove_product(self, name):
#         for p in self.products:
#             if p.name == name:
#                 self.products.remove(p)
#                 self.save()
#                 print("Successfully removed product from inventory.")
#                 return
#
#         print("Product not found.")
#
#     def find_product(self, name):
#         for p in self.products:
#             if p.name == name:
#                 return p
#
#         return None
#
#     def list_products(self):
#         for p in self.products:
#             print(p)
#
#
# def main():
#     inventory = Inventory()
#
#     inventory.add_product(Product("Laptop", 1000, 5))
#     inventory.add_product(Product("Mouse", 25, 20))
#
#     print(inventory.find_product("Laptop"))
#
#     inventory.remove_product("Keyboard")
#
#     inventory.list_products()
#
#
# if __name__ == "__main__":
#     main()
import json
class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def to_dict(self):
        return {
            "name": self.name,
            "phone": self.phone,
            "email": self.email
        }

    @staticmethod
    def from_dict(c):
        return Contact(c["name"], c["phone"], c["email"])

    def __str__(self):
        return f"Name: {self.name}, Phone: {self.phone}, Email: {self.email}"

class ContactBook:
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contacts = self.load()

    def save(self):
        with open(self.filename, "w") as f:
            json.dump([c.to_dict() for c in self.contacts], f, indent=4)

    def load(self):
        try:
            with open(self.filename, "r") as f:
                contacts = json.load(f)
            return [Contact.from_dict(c) for c in contacts]
        except FileNotFoundError:
            return []
        except json.decoder.JSONDecodeError:
            return []

    def add_contact(self, contact):
        self.contacts.append(contact)
        self.save()

    def find_contact(self, name):
        for contact in self.contacts:
            if contact.name == name:
                return contact
        return None

    def delete_contact(self, name):
        for contact in self.contacts:
            if contact.name == name:
                self.contacts.remove(contact)
                print("Contact deleted.")
                self.save()
                return
        print("Contact not found.")

    def list_contacts(self):
        for contact in self.contacts:
            print(contact)

    def edit_contact(self, name, phone, email):
        for contact in self.contacts:
            if contact.name == name:
                contact.phone = phone
                contact.email = email
                print("Contact edited.")
                self.save()
                return
        print("Contact not found.")


def main():

    book = ContactBook()

    while True:
        print(
            " A. Add contact L. List contacts F. Find E. Edit D. Delete Q. Quit\n")
        choice = input().upper()
        if choice == "A":
            book.add_contact(Contact(input("Name: "), input("Phone: "), input("Email: ")))
            print("Contact added.")
        elif choice == "L":
            book.list_contacts()
            print("Contact listed.")
        elif choice == "F":
            print(book.find_contact(input("Name: ")))
        elif choice == "E":
            name = input("Name: ")
            if book.find_contact(name) is not None:
                book.edit_contact(input("Name: "), input("Phone: "), input("Email: "))
            else:
                print("Contact not found.")
        elif choice == "D":
            book.delete_contact(input("Name: "))
        elif choice == "Q":
            break
        else:
            print("Invalid choice.")

    # book.add_contact(Contact(name="Abebe", phone="01 02 03 04", email="rdmt@gmail.com"))
    # book.add_contact(Contact(name="John", phone="01 02 03 04", email="rdmt@gmail.com"))
    # book.add_contact(Contact(name="Sara", phone="01 02 03 04", email="rdmt@gmail.com"))
    #
    # book.list_contacts()
    # contact = book.find_contact("John")
    # contact = book.find_contact("Mike")
    #
    # book.delete_contact("John")
    # book.delete_contact("Mike")
    # print(contact)
    #
    # book.list_contacts()

if __name__ == "__main__":
    main()




