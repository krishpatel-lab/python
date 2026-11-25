'''object orientes approach. (classes , object)'''


# class Animal:
#     a = "lion"    #Variable

#     def hello():   #User-defined function
#         print("This is hello function")

# Animal.hello()

'''
class->  just a blueprint(Attributes/Methods)
object -> instance of the class

Encapsulation
Inheritance
Polymorphism
Data Abstraction
'''


# class Animal:
#     a = "lion"    #Attribute

#     def hello(self):   #Method
#         print("This is hello function")

# obj = Animal()
# obj1 = Animal()

# obj1.hello()
# print(obj.a)

'''
constructor -> jaise hi class ka obj banega constructor
               run hoga , it will ask for some input if 
               not given the code will not work
'''
# class Vehicle:
#     def show(self):
#         print("this is show method")

#     def __init__(self):   #Dunder Methods
#         print("this is constructor")

#     def __init__(self):
#         print("this is 2nd constructor")

# obj = Vehicle() #class initialize class(creating object of the class)
# obj.show()   #calling a method


# class Vehicle:

#     def __init__(self , color , price , fuel_type):
#         self.color = color
#         self.price = price
#         self.fuel_type = fuel_type

#         print(self.color , self.price , self.fuel_type)

# obj = Vehicle("red" , "10lk" , "cng")


'''class attributes
   instance attribute'''


# class Vehicle:
#     name = "krish"    # class attribute

#     def __init__(self , color , price , fuel_type):
#         self.color = color    #instance attribute(object,self,instance)
#         self.price = price
#         self.fuel_type = fuel_type
    
#         print(self.color , self.price , self.fuel_type)

#     def greet(self):
#         print("this is greet method")

#     @staticmethod    #> this is known as decorator
#     def show():
#         print("this is static method")

# obj = Vehicle("red" , "10lk" , "cng")
# obj.show()

'''class method -> for globaly change for every object'''
# class student:
#     school = "DPS"

#     @classmethod     # jo srif class k ander kaam karega
#     def show(cls , new_school):
#         cls.school = new_school
#         print(cls.school)

# s1 = student()
# s2 = student()
# s1.show("KV")
# print(student.school)

'''
Inheritance  -> jab ek class dusri class k sare attributes
aur method ko access kr paye

1. single level  -> ek parent class aur ek child class.
2. multilevel     -> 2 patrent and 2 child class
3. hierarchial    -> 1 parent , multiple class
4. multiple       -> 2 parent , 1 child
5. hybrid         -> combination of 2 type of inheritance
'''

# class Vehicle:
#    name = "Vehicle"

#    def show(self):
#       print("this is vehicle class show method")

# class ElectricCar(Vehicle):        #this is inheritance
#    def hello(self):
#       print("this is electriccar class....")

# obj = ElectricCar()
# obj.show()
# obj.hello()


'''
clid class / derived class -> jo properties(aatributes/methods)
ko inherit karti hai
parent class / base class -> jisme properties (attributes/ method)
hoti hai
'''

# class Vehicle:       #parent class / base class
#    def __init__(self,name):
#       self.name = name

#    def show(self):
#       print(f"this is vehicle class show method , vehicle is {self.name} , {self.battery}")

   

# class ElectricCar(Vehicle):    #clid class / Derived class
#    def __init__(self, name, battery):
#       super().__init__(name)
#       self.battery = battery


#    def hello(self):
#       print(f"this is electriccar class...{self.name} , {self.battery}")


# obj = ElectricCar("BMW" , 1200)
# obj.hello()



'''2. multilevel'''

# class Vehicle:
#    def __init__(self,name):
#       self.name = name

#    def show(self):
#       print(f"This is Vehicle class {self.name}")

# class ElectricCar(Vehicle):
#    def __init__(self,name,battery):
#       super().__init__(name)
#       self.battery = battery

#    def display(self):
#       print("This is ElectricCar Class")

# class PetrolCar(ElectricCar):
#    def __init__(self,name,battery,mileage):
#       super().__init__(name,battery)
#       self.mileage = mileage

#    def show2(self):
#       print(self.name,self.battery,self.mileage)

# obj = PetrolCar("BMW" , 1200 , 12)
# obj.show2()

# class Solution:
#     def countAsterisks(self, s: str) -> int:
#         l = list(s)
#         start = -1
#         end = -1

#         i = 0

#         while i < len(l):
#             if l[i] == "|" and start == -1:
#                 start = i
#             elif l[i] == "|" and start != -1:
#                 end = i
#                 #pair fount start -> end
#                 l = l[:start] + l[end+1:]
#                 i = start
#                 start =-1
#                 end =-1
#                 continue
#             i = i + 1
#         count = 0
#         for ch in l:
#             if ch == "*":
#                 count = count+1
#         return count



'''3. hierarchial    -> ElectricCar and PetrolCar Access only
                        Vehicle class
'''


# class Vehicle:      #Parent class
#     name = "Vehicle"

#     def show(self):
#         print("This is Vehicle class")

# class ElectricCar(Vehicle):   #Child class 1
#     def display(self):
#         print("This is Electric Class")

# class PetrolCar(Vehicle):    #Child class 2
#     def greet(self):
#         print("Hello this is PetrolCar class")

# obj = PetrolCar()
# obj.show()
# print(obj.name)


'''problem is sol'''

# class Vehicle:
#     def __init__(self, model , brand):
#         self.model = model
#         self.brand = brand

#     def start(self):
#         print(f"{self.model} , {self.brand} starting ...")


# class ElectricCar(Vehicle):
#     def __init__(self , model , brand , battery):
#         super().__init__(model,brand)
#         self.battery = battery

#     def show(self):
#         print(f"{self.model} , {self.brand} , {self.battery} starting ...")


# class PetrolCar(Vehicle):
#     def __init__(self , model ,brand ,ltr):
#         super().__init__(model,brand)
#         self.ltr = ltr



#     def run(self):
#         super().start()   #Vehicle class ka func pehle run hoga
#         print(f"{self.model} , {self.brand} , {self.ltr} starting ...")

# obj = PetrolCar("M5" , "BMW" , 14)
# obj.run()


'''4. multiple'''

# class ElectricCar:
#     def show(self):
#         print("This is ElectricCar Class")

# class PetrolCar:
#     def show2(self):
#         print("This is PetrolCar class")

# class HybrideCar(ElectricCar , PetrolCar):
#     pass

# obj = HybrideCar()
# obj.show()
# obj.show2()


'''5. hybrid
combination of 2 type of inheritance  '''


# class A:
#    def show_a(self):
#       print("This is A class")

# class B(A):
#    def show_b(self):
#       print("This is B class")

# class C(A):    #hierarchial inheritance
#    def show_c(self):
#       print("THis is C class")

# class D(B , C):    #multiple inheritance
#    pass    