from abc import abstractmethod, ABC

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

class BMW(Vehicle, ABC):
    def start(self):
        print("BMW starts")

    @abstractmethod
    def stop(self):
        pass

class Mercs(BMW):
    def stop(self):
        print("Benz stops")

        
# v = Vehicle
b = Mercs()
b.start()
b.stop() 



