print("welcome to todo list")

list_of_tasks = []
volume = int(input("how many tasks you have"))

for volume in range(volume):
    class Task:
        def __init__(self, title):
            self.title = title
            self.title = input("enter your task: ")

        def mark_done(self):
            for lists in self.title:
                f"{lists}"
                return list_of_tasks

    class Listcheak(Task):
        global list_of_tasks
        def cheak():
                if not list_of_tasks:
                    print("None")
                    return
                for i, lists in enumerate(list_of_tasks, start=1):
                    print(f"{i}. {lists}")



