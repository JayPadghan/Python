# Polymorphism: It is a concept where a single task can be performed in different ways. In Python, polymorphism allows us to define methods in the child class with the same name as defined in their parent class.

# In this example, we have two classes Car and Electric_Car. The Car class has a method fuel_type() that returns the fuel type of the car. The Electric_Car class is a child class of the Car class and has a method fuel_type() that returns the fuel type of the electric car. Both methods have the same name but different implementations. This is an example of polymorphism.

# Polymorphism allows us to perform a single action in different ways. It gives different functionality based on the object that it is called with. 

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def get_brand(self):
        return self.__brand + " !"
     
    def full_name(self):
        return f"{self.brand} {self.model}"
    
    def fuel_type(self):
        return "Petrol or Diesel"
    
class Electric_Car(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size

    def fuel_type(self):
        return "Electric Charge"

my_tesla = Electric_Car("Tesla", "Model S", "85kWh")
print(my_tesla.fuel_type())

safari = Car("Tata", "Safari")
print(safari.fuel_type())




# Extra baat : In inheritance, the child class inherits the methods from the parent class. However, it is possible to modify a method in a child class that it has inherited from the parent class. This is particularly useful in cases where the method inherited from the parent class doesn’t quite fit the child class. In such cases, we re-implement the method in the child class. This process is known as Method Overriding.