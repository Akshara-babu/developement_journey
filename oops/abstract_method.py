from abc import ABC,abstractmethod

class Bike (ABC):

    @abstractmethod
    def transmission(self): pass

    @abstractmethod
    def start(self): pass

class Pulsar(Bike):

    def transmission(self):
        print("pulsar transmission")

    def start(self):
        print("pulsar start ")

Pulsar_instance=Pulsar()

Pulsar_instance.start()
Pulsar_instance.transmission()


    
