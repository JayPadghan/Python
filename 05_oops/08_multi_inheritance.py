# Create two classes Battery and Engine, and let the Electric_Car class inherit from both, demonstrating multiple inheritance

class Car:
    def __init__(self, brand, model):
        self.__brand = brand      
        self.model = model

    def get_brand(self):
        return self.__brand + " !"
    
    def full_name(self):
        return f"{self.__brand} {self.model}"

class Battery:
    def battery_info(self):
        return "This is battery"
    
class Engine:
    def engine_info(self):
        return "This is engine"

class Electric_Car(Car, Battery, Engine):
    pass

my_tesla = Electric_Car("Tesla", "Model S")
print(my_tesla.battery_info())
print(my_tesla.engine_info())

# this indicates that multi inheritance is possible in python