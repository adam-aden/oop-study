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
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                lines = line.rstrip("\n")
                done = lines.startswith("[x]")
                title = lines[4:]
                task = Task(title, done)
                self.tasks.append(task)

mylist = Todolist()

num_of_tasks = int(input("enter how many tasks"))
for i in range(num_of_tasks):
    add = input("enter tasks")
    mylist.add(add)
    mylist.show()

num_of_done = int(input("enter how many tasks you done"))
for i in range(num_of_done):
    finish = int(input("enter index of task"))
    mylist.complete(finish)
    mylist.show()
    print()
    print("-----------this is pending------------")
    mylist.show_pending()
    print("--------------------------------------")

mylist.save("todo.txt")
print("total is:")

newlist = Todolist()
newlist.load("todo.txt")
newlist.show()

