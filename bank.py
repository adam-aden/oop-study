print("welcome to bank")

class Account:
    def __init__(self, number, username, balance=0):
        self.number = number
        self.username = username
        self.balance = balance

    def deposit(self, amount):
        self.amount = amount
        if self.amount <= 0:
            print("error")
            return
        self.balance = self.balance + amount

    def withdraw(self, amount):
        self.amount = amount
        if amount <= 0 or amount > self.balance:
            print(f"{self.username} not enough money")
            return False
        self.balance = self.balance - amount
        return True

    def __str__(self):
        return f"{self.username}, {self.balance}"

class SavingAccount(Account):
    def __init__(self, number, username, balance, rate):
        super().__init__(number, username, balance)
        self.rate = rate

    def add_interest(self):
        interest = self.rate * self.balance
        self.balance = self.balance + interest
        return

class Bank:
    def __init__(self):
        self.accounts = []
        self.next_number = 1

    def open_account(self, owner):
        acc = Account(self.next_number, owner)
        self.accounts.append(acc)
        self.next_number += 1
        return acc.number
    
    def open_saving(self, owner, rate):
        acc = SavingAccount(self.next_number, owner, 0, rate)
        self.accounts.append(acc)
        self.next_number += 1
        return acc.number

    def find(self, number):
        for acc in self.accounts:
            if acc.number == number:
                return acc
        print(f"can't find '{number}'")
        return None

    def transfer(self, from_owner, to_owner, amount):
        src = self.find(from_owner)
        dst = self.find(to_owner)
        #src.withdraw(amount)
        if src is None or dst is None:
            print("account not found")
            return
        if src.withdraw(amount):
            dst.deposit(amount)
        #I use withdraw and deposit of Account

    def save(self, filename):
        with open(filename, "w", encoding="utf-8") as f:
            for acc in self.accounts:
                f.write(f"{acc.username}|{acc.balance}\n")

    def load(self, filename):
        self.accounts = []
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                if not line:
                    continue
                line = line.rstrip()
                parts = line.split("|")
                name = parts[0]
                balance = float(parts[1])
                acc = Account(name, balance)
                self.accounts.append(acc)



bank = Bank()
n1 = bank.open_account("adam")
n2 = bank.open_saving("adam", 0.015)
bank.find(n1).deposit(500)
bank.find(n2).deposit(1000)
print(n1)
print(n2)
print(bank.find(n1))
print(bank.find(n2))
bank.find(n2).add_interest()
print(bank.find(n2))

bank.save("bank.txt")


print("------------newbank-------------")
newbank = Bank()
newbank.load("bank.txt")
print(newbank.find("adam"))
print(newbank.find("k"))
print("------------newbank-------------")
