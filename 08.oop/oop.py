#  Basic Class and Object
# Problem: Create a Car class with attributes like brand and model. Then create an instance of this class.
# class Car:
#     def __init__(self,model,brand):
#         self.brand = brand
#         self.model = model
        
# new_car = Car("tesla","a1")

# print(new_car.model)

# Class Method and Self
# Problem: Add a method to the Car class that displays the full name of the car (brand and model).


# class Car:
#     def __init__(self,brand,model):
#         self._brand = brand
#         self._model = model

#     def fullName(self):
#         return f"{self._brand}{self._brand}"
        

# new_car = Car("tesla","a1")

# print(new_car.fullName())

# Inheritance
# Problem: Create an ElectricCar class that inherits from the Car class and has an additional attribute battery_size. 

# class Car:
#     def __init__(self,brand,model):
#         self._brand = brand
#         self._model = model

# class ElectricCar(Car):
#     def __init__(self, brand, model,bettery_size):
#         self._bettery_size = bettery_size
#         super().__init__(brand, model)

# new_ElectricCar = ElectricCar("tesal","a1","50kh")

# print(new_ElectricCar._bettery_size)
# print(new_ElectricCar._brand)
# print(new_ElectricCar._model)
        
# Encapsulation
# Problem: Modify the Car class to encapsulate the brand attribute, making it private, and provide a getter method for it.

# class Car:
#     def __init__(self,model,brand):
#         self.__model = model
#         self.__brand = brand


#     def get_model(self):
#         return self.__model
    
#     def get_brand(self):
#         return self.__brand
    
#     def set_model(self,model):
#         self.__model = model
    
#     def set_brand(self,brand):
#         self.__brand = brand
    

# new_car = Car("tesla","a1")

# print(new_car.get_brand())
# print(new_car.get_model())

# new_car.set_brand("mahindra")
# new_car.set_model("A+")

# print(new_car.get_brand())
# print(new_car.get_model())


# Polymorphism
# Problem: Demonstrate polymorphism by defining a method fuel_type in both Car and ElectricCar classes, but with different behaviors.

# class Car:
#     def __init__(self,model,brand):
#         self._model = model
#         self._brand = brand

#     def fuel_type():
#         return "petrol and disel"
    
# class ElectricCar(Car):
#     def __init__(self, model, brand):
#         super().__init__(model, brand)
    
#     def fuel_type():
#         return "changering point"
    
# print(Car.fuel_type())   

#  Class Variables
# Problem: Add a class variable to Car that keeps track of the number of cars created.


# class Car:
#     count_car = 0
    
#     def __init__(self,model,brand):
#         self._model = model
#         self._brand = brand
#         Car.count_car +=1

# Car("mahindra","Maruti")
# Car("mahindra","Maruti")
# Car("mahindra","Maruti")
# Car("mahindra","Maruti")

# print(Car.count_car)

# Car("mahindra","Maruti")

# print(Car.count_car)

# Static Method
# Problem: Add a static method to the Car class that returns a general description of a car.

# class Car:
#     def __init__(self,model,brand):
#         self._brand = brand
#         self._model = model
    
#     @staticmethod
#     def car_decription():
#         return "this is amzing car"
    
# # print(Car.car_decription())

# new_car = Car("tata","A1")
# print(new_car.car_decription())


# Property Decorators
# Problem: Use a property decorator in the Car class to make the model attribute read-only.   

# class Car:
#     def __init__(self,brand,model):
#         self.__brand = brand
#         self.__model = model

#     def get_brand(self):
#         return self.__brand
    
#     def set_brand(self,brand):
#          self.__brand = brand
    
#     @property
#     def model(self):
#         return self.__model
    
    

# new_car = Car("tata","a1")

# new_car.set_brand("city") 

# print(new_car.get_brand())

# print(new_car.model)
        
        
    



        
    