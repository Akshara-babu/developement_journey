class mobile:

    def __init__(self,image,name,price,rating):   #__init__(constructor)

        self.image=image
        self.name=name
        self.price=price
        self.rating=rating

    def display(self):

        print(self.image,self.name,self.price,self.rating)

mobile_instance1=mobile("iphone16.jpg","iphone16",120000,4.5)
mobile_instance1.display()