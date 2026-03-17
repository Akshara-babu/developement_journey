class Biriyani:

    name:str
    price:int
    type:str

    def set_biriyani(self,name,price,type):

        self.name=name
        self.price=price
        self.type=type
        #initialise attribute,initialise variables


    def display(self):

        print(self.name,self.price,self.type)

Biriyani_instance=Biriyani()

Biriyani_instance.set_biriyani("chicken biriyani",150,"chicken")

Biriyani_instance.display()



Biriyani_instance=Biriyani()

Biriyani_instance.set_biriyani("dum biriyani",200,"beef")

Biriyani_instance.display()
