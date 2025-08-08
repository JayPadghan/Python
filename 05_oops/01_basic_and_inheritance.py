#This code demonstrates the basics of defining a class, creating an instance, and accessing instance attributes

# A class is a blueprint for creating objects (instances). It defines the properties and behaviors that all objects of the class will have.
 
# The __init__ method is a special method in Python classes, known as the constructor. It is automatically called when a new instance of the class is created. 

# self -> is a reference to the current instance of the class. It is used to access variables that belong to the class.
 
# brand and model are parameters passed to the constructor when a new Car object is created. 
# self.brand = brand assigns the value of the brand parameter to the brand attribute of the instance.   self.model = model assigns the value of the model parameter to the model attribute of the instance.

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    # adding a method 
    def full_name(self):
        return f"{self.brand} {self.model}"

my_car = Car("Tata", "Nano")   # The __init__ method is called with the arguments "Tata" and "Nano", initializing the brand and model attributes of the my_car instance.

# print(my_car.model)
# print(my_car.brand)
# print(my_car.full_name())




# Inheritance
 # Inheritance is a mechanism in which a new class inherits attributes and methods from an existing class. The existing class is called the base class or parent class, and the new class is called the derived class or child class.

# The derived class inherits all the attributes and methods of the base class, and can also define additional attributes and methods.

# The super() function is used to call the __init__ method of the base class from the __init__ method of the derived class. This allows the derived class to initialize the attributes of the base class.

class Electric_Car(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size

my_tesla = Electric_Car("Tesla", "Model S", "85kWh")
print(my_tesla.brand)
print(my_tesla.full_name())