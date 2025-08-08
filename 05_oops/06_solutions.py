# Use a property decorator in the Car class to make the model attribute read-only

# A property decorator is used to define a read-only property in a class. It allows us to define a method that can be accessed like an attribute, but cannot be set directly. In this case, we want to make the model attribute read-only, so it can be accessed but not modified directly.

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.__model = model  # Use a private attribute for model

    @property # Property decorator to define a read-only property
    def model(self):
        return self.__model

my_car = Car("Tata", "Nano") 
print(my_car.model)  # Output: Nano 

# Attempting to set the model attribute will raise an AttributeError 
# my_car.model = "Indica"  # Uncommenting this line will raise an error 
