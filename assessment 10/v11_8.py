class Laptop :
    def __init__(self,price):
        self.price = price
    def discount(self , percent):
        discount_amount = self.price * percent / 100
        self.price -= discount_amount
        print("Final price :",self.price)

l = Laptop(50000)
l.discount(10)        