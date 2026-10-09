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
        self.balance = self.balance + self.amount

    def withdraw(self, amount):
        self.amount = amount
        if self.balance <= 0:
            print("error")
            return
        self.balance = self.balance - self.amount

    def __str__(self):
        return f"{self.username}, {self.balance}"

class Bank:
    def __init__(self):
        self.accounts = []

    def open_account(self, owner):
        owneracc = Account(owner)
        self.accounts.append(owneracc)

    def find(self, owner):
        for acc in self.accounts:
            if acc.username in owner:
                return acc
        return None

    def transfer(self, from_owner, to_owner, amount):
        src = self.find(from_owner)
        dst = self.find(to_owner)
        src.withdraw(amount) 
        dst.deposit(amount)
        #I use withdraw and deposit of Account


bank = Bank()
bank.open_account("somchai")
bank.open_account("k")
bank.find("somchai").deposit(300) #I have to add deposit
bank.transfer("somchai", "k", 200)
print(bank.find("somchai"))
print(bank.find("k"))


