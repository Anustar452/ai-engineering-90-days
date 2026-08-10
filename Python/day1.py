# name = "Abebe"
# age = 25
# height = 1.75
# is_student = False
#
# print(f"Hello, {name}")
# user_input = input("Enter something: ")
# print(f"You entered: {user_input}")
# yearsOfExperience = int(input("How many years of experience? "))
# print(f"You entered: {yearsOfExperience}")
# choice = input("Convert (C) to F, or (F)ahrenheit to C. Enter Your Choice...\n").upper()
# if choice == "C":
#     celsius = float(input("Enter Celsius: "))
#     print(f"{celsius}°C = {(celsius * 9/5) + 32}°F")
# elif choice == "F":
#     fahrenheit = float(input("Enter Fahrenheit: "))
#     print(f"{fahrenheit}°F = {(fahrenheit - 32) * 5/9:.3f}°C")
# else:
#     print("Invalid Choice")

# weight = float(input("Enter your weight:..."))
# height = float(input("Enter your height:..."))
# bmi = weight / (height ** 2)
#
# if bmi < 18.5:
#     print("You are underweight")
# elif bmi < 25:
#     print("You are normal")
# elif bmi < 30:
#     print("You are Overweight")
# else:
#     print("You are obese")

# fruits = ["apple", "banana", "cherry"]
# print(fruits.pop())
# print(fruits)

# person = {"name": "Abebe", "age": 25}
# person["city"] = "Addis Ababa"
# print(person.get("age"))
# for key, value in person.items():
#     print(f"{key}:",value)

# numbers = list(range(1,21))
# squares = [n**2 for n in numbers]
# evens = [n for n in numbers if n % 2 == 0]
# print(squares)
# odd_squares = [n**2 for n in numbers]
# print(evens)

# text = input()

# def print_info(**details):
#     for key, value in details.items():
#         print(f"{key}: {value}")
#
# print_info(name="Abebe", role="Student", goal="AI Engineer")

# def stats(*numbers):
#     return sum(numbers), sum(numbers) / len(numbers)
# total, avg = stats(4, 8, 15, 16, 23, 42)
# print(f"Total: {total}, Average: {avg:.2f} ")

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b==0 :
        return "Error: divide by zero"
    return a / b

def calculate(num1, op, num2):
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide
    }
    if op not in operations:
        print("Invalid operation")
    return operations[op](num1, num2)

def main():
    num1 = float(input("Enter first number: "))
    op = input("Enter operation: ")
    num2 = float(input("Enter second number: "))
    print("Result: ", calculate(num1, op, num2))

if __name__ == "__main__":
    main()