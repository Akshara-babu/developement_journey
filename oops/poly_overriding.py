"""
2) method overriding

    child class redefined the method that is already defined in parent class
"""
class parent:

    def vehicle (self):

        print("swift")

    def vehicles(self):

        print("eon")

class child(parent):

    def vehicle (self):

        print("creta")

    def vehicles (self):

        print("defender")

child_instance=child()

child_instance.vehicle()
child_instance.vehicles()


