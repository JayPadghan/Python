#Question : Add a static method to the Car class taht returns a general description of a car

# A static method is a method that belongs to a class rather than an instance of the class. It does not require any access to the instance or class objects. Static methods are used when some functionality is logically related to a class but does not depend on instance specific data or class-specific data

# Declared using @staticmethod decorator  
class Car:
    total_cars = 0

    def __init__(self, brand, model):
        self.__brand = brand
        self.model = model
        Car.total_cars += 1

    def get_brand(self):
        return self.__brand + " !"
    
    def full_name(self):
        return f"{self.__brand} {self.model}"
    
    @staticmethod
    def car_description():
        return "Car is means of transportation"
    

my_car = Car("Tata", "Safari")
# print(my_car.get_car_description());          # will give an error 
print(my_car.car_description());          # will give an error 

print(Car.car_description());  # car_description() method is called on the class itself without needing an instance. 
