class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
        
    def info(self):
        print(f"Название: {self.name}, Цена:{self.price}, Кол-во:{self.quantity}")
    
    def apply_discount(self, percent):
        discount = self.price * percent / 100
        self.price -= discount

    def sell(self, amount):
        if amount <= self.quantity:
            self.quantity -= amount
            print (amount)
        else:
            print("недостаточно")


p1 = Product("Чай", 500, 8)
p1.info
p1.apply_discount(3)
p1.sell(7)
p1.sell(9)