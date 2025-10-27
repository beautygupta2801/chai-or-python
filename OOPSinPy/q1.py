'''class Car:
    brand=None
    model=None
    
my_car=Car()    
'''
# when u want to add a value then u have to write special syntax
'''
class Car:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
        
    def display(self):
        return f"{self.brand} {self.model}"
        
    
my_car=Car("Toyota","Corolla")
print(my_car.brand)    
print(my_car.display())
'''    
# self a keyword to establish communication between instance and class



# ------inheritance-----------------------------------

'''class ElectricCar(Car):
    def __init__(self,brand,model,battery_sz):
        super().__init__(brand,model)   //# Call Parent's __init__
        self.battery_sz=battery_sz
my_tesla=ElectricCar("Tesla","Safari","85kwh")
print(my_tesla.battery_sz)'''


# ------encapsulation-----------------------------------
''''
encapsulation=>methd to make things more secure such that not everyone could access it use private mthd and used get mthd to acess thing 
data type ya variable ke aage __brand__ lagaenge  to wo prvte ho gya
'''
class Car:
    def __init__(self,brand,model):
        self.__brand=brand
        self.model=model
    
    def get_brand(self):
        return self.__brand+"!"
        
    def display(self):
        return f"{self.brand} {self.model}"
    
    def fuel_type():
        return "electric charge"


my_car=Car("Toyota","Corolla")
print(my_car.get_brand()) 



# ------Polymorphism-----------------------------------

class Car:
    total_car=0
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
        Car.total_car+=1
        
    def display(self):
        return f"{self.brand} {self.model}"
    
    def fuel_type(self):
        return "petrol or diesel"
    @staticmethod
    def general_type():
        return "car is means of transport"
    
    @property
    def model(self):
        return self.__model
        
        
    
my_car=Car("Toyota","Corolla")

class ElectricCar(Car):
    def __init__(self,brand,model,battery_sz):
        super().__init__(brand,model)   # Call Parent's __init__
        self.battery_sz=battery_sz
        
    def fuel_type(self):
        return "electric charge"    
my_tesla=ElectricCar("Tesla","Safari","85kwh")
safari=Car("tata","safari")
bubu=Car("hii","bye")
print(my_tesla.fuel_type())
print(safari.fuel_type())
print(Car.total_car)


# ------StaticMrthod-----------------------------------
# print(my_car.general_type())
print(Car.general_type())


# ----------------decorator property to make thing readonly-----------------
# my_car.model="city"
print(my_car.model)




