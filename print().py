print("welcome to todo list")

class Task:
    def __init__(self, title, done=False):
            self.title = title
            self.done = done

    def mark_done(self):
        if self.done == True:
              return f"[x] {self.title}"          
        
    def __str__(self):
        if self.done == False:
              return f"[ ] {self.title}"


f = Task("eat food")
t = Task("eat food").mark_done
print(t)
print(f)

    

