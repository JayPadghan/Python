# Demonstrate the use of isinstance() to check if my_tesla is an instance of Car and Electric_Car.

class Car:
    def __init__(self, brand, model):
        self.__brand = brand  
        self.model = model

    def get_brand(self):
        return self.__brand + " !"
    
    def full_name(self):
        return f"{self.__brand} {self.model}"


class Electric_Car(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size


my_tesla = Electric_Car("Tesla", "Model S", "85kWh")
print(isinstance(my_tesla, Car))
print(isinstance(my_tesla, Electric_Car))