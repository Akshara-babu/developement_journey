
class GrandParent:

    def properties(self):

        print("grandparent property method")

class parent(GrandParent): #parent inherit grandparent class

    def house(self):

        print("parent house method")

class child(parent): #child inherit parent class   

    pass

child_inheritance=child()

child_inheritance.house()

child_inheritance.properties()
