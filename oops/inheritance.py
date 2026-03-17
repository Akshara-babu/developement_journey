class parent:

    def house(self):

        print("parent class house method")

class child(parent):#single level inheritance  #child class inherit parent class , so child class access object and attributes from parent class

    def mobile(self):

        print("child class mobile method")

child_instance=child()

child_instance.mobile()

child_instance.house()