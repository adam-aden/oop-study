#I need to show book and e-book we have and show

#I need to make it ask how many book that user want and show 

#I need to make it think price of book and e-book and plus the total
#and show total price of both
print("welcome to book store")

class Item:
        def __init__(self, name, price, quantity):
                self.name = name
                self.price = price
                self.quantity = quantity
                print(f"name of book: {self.name}, price : {self.price}")
                print()

                self.quantity = int(input("how many books do you want to buy? "))
                print(f"name of book: {self.name}, price: {self.price} quantity: {self.quantity}")


berserk = Item("berserk", 500, 0)
lookback = Item("lookback", 300, 0)

class Show:
    def show_total(self, book_list):
            for book in book_list:
                    print(f"total: {book.name}, price: {book.price} quantity: {book.quantity}")


class Price:
       def total_price(self, book_list):
              total = 0
              for book in book_list:
                     total = book.price * book.quantity + total
                     print(f"total price of {book.name} is {total}")

              
print("---------------------------------------------------")

show_answer = Show()
show_answer.show_total([berserk, lookback])

price_answer = Price()
price_answer.total_price([berserk, lookback])

print("---------------------------------------------------")
