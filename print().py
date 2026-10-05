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
        self.tasks[index - 1].mark_done()

    def remove(self, index):
        self.tasks.pop(index - 1)

    def show(self):
        for i, task in enumerate(self.tasks, start= 1):
            print(f"{i}. {task}")
        
mylist = Todolist()
mylist.add("take a shower")
mylist.add("read a book")
mylist.add("running")
mylist.complete(1)
mylist.remove(3)
mylist.show()