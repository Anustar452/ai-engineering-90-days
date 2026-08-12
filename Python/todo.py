import json

class Task:
    def __init__(self, title, done=False):
        self.title = title
        self.done = done
    def to_dict(self):
        return {"title": self.title, "done": self.done}

    @staticmethod
    def from_dict(data):
        return Task(data["title"], data["done"])
    def __str__(self):
        status = "x" if self.done else ""
        return f"{self.title}: {status}"

class TodoList:
    def __init__(self, filename = "todos.json"):
        self.filename = filename
        self.tasks = self.load()

    def load(self):
        try:
            with open(self.filename, "r") as f:
                data = json.load(f)
            return [Task.from_dict(d) for d in data]
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            return []

    def save(self):
        with open(self.filename, "w") as f:
            json.dump([t.to_dict() for t in self.tasks], f, indent=2)

    def add(self, title):
        self.tasks.append(Task(title))
        self.save()

    def complete(self, index):
        if index< 0 or index >= len(self.tasks):
            raise IndexError("No task at that number")
        self.tasks[index].done = True
        self.save()

    def delete(self, index):
        if index < 0 or index >= len(self.tasks):
            raise IndexError("No task at that number")
        removed = self.tasks.pop(index)
        self.save()
        return removed

    def list_tasks(self):
        if not self.tasks:
            print("No tasks yet.")
        for i, task in enumerate(self.tasks, 1):
            print(f"{i}. {task}")

    def search(self, keyword):
        return [t for t in self.tasks if keyword.lower() in t.title.lower()]

def main():
    todos = TodoList()
    while True:
        print("\n(A)dd (L)ist (C)omplete (S)earch (D)elete (Q)uit")
        choice = input("> ").upper()

        if choice == "A":
            todos.add(input("Task: "))
        elif choice == "L":
            todos.list_tasks()
        elif choice == "C":
            try:
                todos.complete(int(input("Task number to complete: "))-1)
                print("Marked done.")
            except (ValueError, IndexError) as e:
                print(f"Error: {e}")
        elif choice == "S":
            if todos.search(input("Task keyword: ")):
                print("Found task.")
                return
            print("Task not found.")

        elif choice == "D":
            try:
                removed = todos.delete(int(input("Task number to remove: "))-1)
                print("Marked removed: ", removed.title)

            except (ValueError, IndexError) as e:
                print(f"Error: {e}")
        elif choice == "Q":
            break

        else:
            print("Invalid choice on branch.")

if __name__ == "__main__":
    main()





# git practice
