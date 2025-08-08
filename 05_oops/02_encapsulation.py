# Encapsulation : It describes the idea of wrapping data and the methods that work on data within one unit. This puts restrictions on accessing variables and methods directly and can prevent the accidental modification of data. To prevent accidental change, an object’s variable can only be changed by an object’s method. Those types of variables are known as private variable.

# We modify the last file code to make the brand attribute private and add a getter method to access the value of the private attribute. Private attribute is accessible in its class only. If other classes or objects want to access the private attribute, they must use the getter method.

class Car:
    def __init__(self, brand, model):
        self.__brand = brand        # making brand private by adding __
        self.model = model

    # getter method : to get the value of the private attribute . 
    def get_brand(self):
        return self.__brand + " !"
    
    def full_name(self):
        return f"{self.__brand} {self.model}"


class Electric_Car(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size


my_tesla = Electric_Car("Tesla", "Model S", "85kWh")
# print(my_tesla.brand)  # This will give an error as brand is private
print(my_tesla.get_brand())