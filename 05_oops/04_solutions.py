# Add a class variable to Car that keeps track of the total number of cars created. 

class Car:
    total_cars = 0

    def __init__(self, brand, model):
        self.__brand = brand
        self.model = model
        Car.total_cars += 1

    def get_brand(self):
        return self.__brand + " !"
    
    def full_name(self):
        return f"{self.__brand} {self.model}" # f-string indicates formatted string which is used to format the string means to insert the value of the variable in the string.
    
    def fuel_type(self): 
        return "Petrol or Diesel"
    
class Electric_Car(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size

    def fuel_type(self):
        return "Electric Charge"

Electric_Car("Tesla", "Model S", "85kWh")

Car("Tata", "Safari")
Car("Tata", "Nexon")

print(Car.total_cars)