'''POLYMORPHISM ->  method overridding '''

# class A:
#     def show(self):
#         print("This is parent class A")

# class B(A):
#     def show(self):
#         print("This is child class B")

# obj = B()
# obj.show()


'''ENCAPSULATION'''

# class Student:
#     def __init__(self):
#         self.name = "krish"  #Public Attribute
#         self._age = 20       #Protected Attribute
#         self.__marks = 100   #Private Attribute(kabhi bhi class 
#                              #k bhar direct access nhi ho skta  h)
    
#     #for private attribute access method
#     def show(self):      #Getter method
#         print(self.__marks)
# obj = Student()
# print(obj.name)
# print(obj._age)
# # print(obj.__marks)     #give error
# obj.show()




# class Student:
#     def __init__(self):
#         self.name = "krish"  #Public Attribute
#         self._age = 20       #Protected Attribute
#         self.__marks = 100   #private attribute

#     def get_marks(self):     #Getter method
#         print(self.__marks)

#     def set_marks(self,marks):   #Setter method
#         self.__marks = marks

#     def __secret(self):          #Private Method
#         print("This is Private Method")

#     def show(self):
#         self.__secret()

# obj = Student()
# obj.set_marks(55)
# print(obj.name)
# print(obj._age)
# obj.get_marks()
# obj.show()