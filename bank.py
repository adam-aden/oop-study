print("welcome to bank")

class Account:
    def __init__(self, username, balance=0):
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
    def __init__(self, username, balance, rate):
        super().__init__(username, balance)
        self.rate = rate

    def add_interest(self):
        interest = self.rate * self.balance
        self.balance = self.balance + interest
        return


class Bank:
    def __init__(self):
        self.accounts = []

    def open_account(self, owner):
        owneracc = Account(owner)
        self.accounts.append(owneracc)

    def find(self, owner):
        for acc in self.accounts:
            if acc.username == owner:
                return acc
        print(f"can't find '{owner}'")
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
                balance = int(parts[1])
                acc = Account(name, balance)
                self.accounts.append(acc)



bank = Bank()
bank.open_account("somchai")
bank.open_account("k")
bank.find("somchai").deposit(300) #I have to add deposit
bank.transfer("somchai", "k", 200)
print(bank.find("somchai"))
print(bank.find("k"))
print(bank.find("Nobody"))

s = SavingAccount("somchai", 1000, 0.015)
s.add_interest()
print(f"insaving is {s}")
s.withdraw(5000)


bank.transfer("somchai", "k", 5000)
print(bank.find("somchai"))
print(bank.find("k"))

bank.save("bank.txt")


print("------------newbank-------------")
newbank = Bank()
newbank.load("bank.txt")
print(newbank.find("somchai"))
print(newbank.find("k"))
print("------------newbank-------------")
