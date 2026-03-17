#7. Create a class Product with a constructor that initializes product name and price. Print the product details.

class product:

    def __init__(self,name,price):

        self.name=name
        self.price=price

    def display(self):

        print(self.name,self.price)

person_instance=product("wipes",80)

person_instance.display()
        