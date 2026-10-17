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
        return f"{self.username}, money:{self.balance}"

class SavingAccount(Account):
    def __init__(self, number, username, balance, rate):
        super().__init__(number, username, balance)
        self.rate = rate

    def add_interest(self):
        interest = self.rate * self.balance
        self.balance = self.balance + interest

    def __str__(self):
        return f"{super().__str__()}, rate:{self.rate}"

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

    def transfer(self, from_number, to_number, amount):
        src = self.find(from_number)
        dst = self.find(to_number)
        if src is None or dst is None:
            print("account not found")
            return
        if src.withdraw(amount):
            dst.deposit(amount)
        #I use withdraw and deposit of Account

    def save(self, filename):
        with open(filename, "w", encoding="utf-8") as f:
            for acc in self.accounts:
                if isinstance(acc, SavingAccount):
                    f.write(f"saving|{acc.number}|{acc.username}|{acc.balance}|{acc.rate}\n")
                else:
                    f.write(f"account|{acc.number}|{acc.username}|{acc.balance}\n")

    def load(self, filename):
        self.accounts = []
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                if not line:
                    continue
                line = line.rstrip()
                parts = line.split("|")
                kind = parts[0]
                number = int(parts[1])
                name = parts[2]
                balance = float(parts[3])
                acc = Account(number, name, balance)

                if kind == "saving":
                    rate = float(parts[4])
                    acc = SavingAccount(number, name, balance, rate)
                else:
                    acc = Account(number, name, balance)

                self.accounts.append(acc)


        biggest = 0
        for acc in self.accounts:
            if acc.number > biggest:
                biggest = acc.number
        self.next_number = biggest + 1

bank = Bank()
while True:
    print("1.open account 2.open saving 3.deposit 4.transfer 5.show 6.save 7.load 0.exit")
    print("8.add interest")
    x = input("enter choice")

    if x == "1":
        name = input("enter your name")
        number = bank.open_account(name)
        print("you account number:", number)

    elif x == "0":
        break
    
    elif x == "2":
        name = input("enter your name")
        number = bank.open_saving(name, 0.015)
        print("your account id number:", number)

    elif x == "3":
        try:
            id = int(input("enter your account id number"))
            moneyadd = float(input("enter how much you add money"))
        except ValueError:
            print("enter number")
        try:
            bank.find(id).deposit(moneyadd)
            print(bank.find(id))
        except AttributeError, NameError:
            print()

    elif x == "4":
        from_number = int(input("enter your id account"))
        amount = float(input("enter how much"))
        to_number = int(input("enter account you want to transfer"))
        bank.transfer(from_number, to_number, amount)
        print(f"{from_number} -> {to_number}")

    elif x == "5":
        try:
            watch = int(input("enter id user to show"))
            print("-------------------------------------")
            print(bank.find(watch))
            print("-------------------------------------")
        except AttributeError:
            print()

    elif x == "6":
        bank.save("bank.txt")
        print("saved")

    elif x == "7":
        try:
            bank.load("bank.txt")
            print("loaded")
            for acc in bank.accounts:
                print(acc.number)
        except FileNotFoundError:
            print("not saved file yet")

    elif x == "8":
        id_saving = int(input("enter saving account id:"))
        answer = bank.find(id_saving)
        if isinstance(answer, SavingAccount):
            answer.add_interest()
            print(answer)
        else:    
            print("can't find id/not a saving account")

