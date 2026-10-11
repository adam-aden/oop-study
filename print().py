print("welcome to todo list")

class Task:
    def __init__(self, title, done=False):
            self.title = title
            self.done = done

    def mark_done(self, done=True):
        self.done = done

    def __str__(self):
        if self.done == False:
            return f"[ ] {self.title}"
        elif self.done == True:
            return f"[x] {self.title}"

class Todolist:
    def __init__(self):
        self.tasks = []
        
    def add(self, title):
        task = Task(title)
        self.tasks.append(task)
    
    def complete(self, index):
        if index < 1 or index > len(self.tasks):
            print("something wrong")
            return
        self.tasks[index - 1].mark_done()

    def remove(self, index):
        if index < 1 or index > len(self.tasks):
            print("something wrong")
            return
        self.tasks.pop(index - 1)

    def show(self):
        for i, task in enumerate(self.tasks, start= 1):
            print(f"{i}. {task}")

    def show_pending(self):
        for i, task in enumerate(self.tasks, start=1):
            if not task.done:
                print(f"{i}. {task}")

    def save(self, filename):
        with open(filename, "w", encoding="utf-8") as f:
            for task in self.tasks:
                f.write(f"{task}\n")

    def load(self, filename):
        self.tasks = []
        try:
            with open(filename, "r", encoding="utf-8") as f:
                for line in f:
                    lines = line.rstrip("\n")
                    done = lines.startswith("[x]")
                    title = lines[4:]
                    task = Task(title, done)
                    self.tasks.append(task)
        except FileNotFoundError:
            self.tasks = []

mylist = Todolist()

while True:
    print("1.add 2.remove 3.complete 4.show 0.exit s.save l.load")
    choice = input("choice: ")

    if choice == "s":
        mylist.save("todo.txt")
        print("file saved")
        mylist.show()

    elif choice == "l":
        mylist.load("todo.txt")
        print("loaded")
        mylist.show()

    elif choice == "1":
        value = int(input("enter value tasks(add)"))
        for i in range(value):
            taskadd = input("enter tasks: ")
            mylist.add(taskadd)
            mylist.show()

    elif choice == "2":
        try:
            mylist.show
            value = int(input("enter index of tasks(remove)"))
        except ValueError:
            print("enter number")
            continue
        mylist.remove(value)
        mylist.show_pending()
        
    elif choice == "3":
        try:
            mylist.show()
            value = int(input("enter index tasks that you complete"))
        except ValueError:
            print("enter number")
            continue
        mylist.complete(value)
        mylist.show()

    elif choice == "4":
        mylist.show()

    elif choice == "0":
        break

    else: print("invalid choice")

print("----------------result----------------")
newlist = Todolist()
newlist.load("todo.txt")
newlist.show()


