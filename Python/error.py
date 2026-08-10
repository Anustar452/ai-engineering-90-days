# with open("diary.txt", "w") as f:
#     f.write("Today I started learning file I/O.\n")
#
# with open("diary.txt", "r") as f:
#     print(f.read())
from pprint import pprint
from random import choice

# with open("first.txt", "w") as f:
#     f.write("Hello AI Engineering.\n")
# with open("first.txt", "r") as f:
#     print(f.read())

# filename = input("Enter your favorite file name to open: ...\n")
# try:
#     with open(filename, "r") as file:
#         print(file.read())
# except FileNotFoundError:
#     print("File not found")
# finally:
#     print("Closing file...")
#     print("File closed.")

# def log_message(mess):
#     try:
#         with open("log.txt", "r+") as log:
#             log.write(mess + "\n")
#         with open("l.txt", "r") as log:
#             print(log.read())
#     except FileNotFoundError:
#         print("Log file not found.")
#
# log_message("testing r+")

# while True:
#     try:
#         a = float(input("First number:"))
#         b = float(input("Socond number:"))
#         print(f"Result: {a/b}")
#         break
#     except ValueError:
#         print("Please enter a number")
#     except ZeroDivisionError:
#         print("Cannot divide by zero")

# class NegativeAgeError(Exception):
#     pass
# def set_age(age):
#     if age < 0:
#         raise NegativeAgeError()
#     return age
#
# try:
#     set_age(int(input("Enter age: ")))
# except NegativeAgeError as e:
#     print(f"Error: {e}")

NOTES_FILE = "notes.txt"

def add_note(text):
    with open(NOTES_FILE, "a") as f:
        f.write(text + "\n")
    print("Note added.")

def view_notes():
    try:
        with open(NOTES_FILE) as f:
            notes = f.readlines()
        if not notes:
            print("No notes added.")
        for i, note in enumerate(notes):
            print(f"{i+1}. {note.strip()}")
    except FileNotFoundError:
        print("No notes file found.")

def delete_note(number):
    try:
        with open(NOTES_FILE) as f:
            notes = f.readlines()
        index = number-1
        if index < 0 or index >= len(notes):
            raise IndexError("That note number does not exist.")
        removed = notes.pop(index)
        with open(NOTES_FILE, "w") as f:
            f.writelines(notes)
        print(f"Note deleted: {removed.strip()}")

    except FileNotFoundError:
        print("No notes file found.")
    except IndexError as e:
        print(f"Error deleting note: {e}")

def edit_note(number, text):
    try:
        with open(NOTES_FILE) as f:
            notes = f.readlines()
        index = number-1
        if index < 0 or index >= len(notes):
            raise IndexError("That note number does not exist.")
        # edited = notes.pop(index)
        old_note = notes[index]
        new_note = input("Enter new note:...\n ")
        notes[index] = new_note + "\n"
        with open(NOTES_FILE) as f:
            f.writelines(notes)
        print(f"Note edited: {old_note.strip()}")

    except FileNotFoundError:
        print("No notes file found.")
    except IndexError as e:
        print(f"Error editing note: {e}")

def main():
    while True:
        choice = input("\n(A)dd, (V)iew, (D)elete, (E)dit, (Q)uit: ").upper()
        if choice == "A":
            add_note(input("Enter note:...\n "))
        elif choice == "V":
            view_notes()
        elif choice == "D":
            try:
                delete_note(int(input("Enter note number to delete:...\n ")))
            except ValueError:
                print("That note number does not exist.")
        elif choice == "E":
            try:
                number = int(input("Enter note number to edit:...\n "))
                new_text = input("Enter new note:...\n ")
                edit_note(number, new_text)
            except ValueError:
                print("That note number does not exist.")
        elif choice == "Q":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()

