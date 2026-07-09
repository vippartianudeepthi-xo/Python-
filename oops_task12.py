# task:Practice using classes and objects by writing a program to create Laptop object.

class Laptop:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def display(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Price:", self.price)

laptop1 = Laptop("hp", "pavallion plus", 85000)
laptop1.display()



