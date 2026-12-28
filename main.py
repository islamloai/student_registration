# print("Hello World")
# print(5+2)
# print("the nnumber is :" , 5+2)
# name ="islam"
# age=3
# print(name)
# print(age)
# print(type(name))
# print(type(age))
# name = input("Read your name :")
# age = input("Read your age :")
# print(name)
# print(age)
# number1 = int(input("number 1 is  :"))
# number2 = int(input("number 2 is  :"))
# sum = number1 + number2
# print(sum)
# number =int(input("Enter your degree:"))
# if number>=50:
#     print("Your pass")
# else :
#     print("Your fail")
# for i in range(1,6):
#  print(i)
# i=1
# while i<=5:
#     print(i)
#     i=i+1
# student =["islam","ahmad","omer","suad"]
# for i in student:
#     print(i)
# name =str(input("Enter your name: "))
# mark1=int(input("Enter your marks: "))
# mark2=int(input("Enter your marks: "))
# mark3=int(input("Enter your marks: "))
# avg=(mark1+mark2+mark3)/3
# if avg>=50:
#     print("Your passed")
# else:
#     print("Your failed")
# print("the student name is : ",name ,"and your marks are : ",avg)
# student ={
#     "name":"islam",
#     "age":22,
#     "avg":95
# }
# print(student["name"])
# student["age"] =23
# student["caty"]="Amman"
# print(student)
# student =("islam","ahmad","omer")
# print(student[1])
# number={10,10,20,20,20,30,50,50,90}
# print(number)
# def welcome():
#     print("Welcome to Python")
#
# welcome()
# welcome()
# tasks = []
#
# def add_task():
#     task = input("Enter task: ")
#     tasks.append(task)
#     print("Task added successfully!")
#
# def show_tasks():
#     if len(tasks) == 0:
#         print("No tasks found")
#     else:
#         for i in range(len(tasks)):
#             print(i + 1, tasks[i])
#
# def delete_task():
#     show_tasks()
#     number = input("Enter task number: ")
#
#     if number.isdigit():
#         number = int(number)
#         if 1 <= number <= len(tasks):
#             tasks.pop(number - 1)
#             print("Task deleted successfully!")
#         else:
#             print("Invalid task number")
#     else:
#         print("Invalid task number")
#
# while True:
#     print("\n===== Task Manager =====")
#     print("1. Add Task")
#     print("2. Show Tasks")
#     print("3. Delete Task")
#     print("4. Exit")
#
#     choice = input("Enter your choice: ")
#
#     if choice == "1":
#         add_task()
#     elif choice == "2":
#         show_tasks()
#     elif choice == "3":
#         delete_task()
#     elif choice == "4":
#         print("Goodbye!")
#         break
#     else:
#         print("Invalid choice")
#
#
# Calculator = []
# def Addition():
#     i=int(input("Enter a number: "))
#     j=int(input("Enter another number: "))
#     addition=i+j
#     Calculator.append(addition)
#     print(Calculator)
#
# def Subtraction():
#     i=int(input("Enter a number: "))
#     j=int(input("Enter another number: "))
#     subtraction=i-j
#     Calculator.append(subtraction)
#     print(Calculator)
#
# def Multiplication():
#     i=int(input("Enter a number: "))
#     j=int(input("Enter another number: "))
#     multiplication=i*j
#     Calculator.append(multiplication)
#     print(Calculator)
#
# def Division():
#     i=int(input("Enter a number: "))
#     j=int(input("Enter another number: "))
#     if j==0:
#         print("Division by zero")
#     else :
#         division=i/j
#         Calculator.append(division)
#         print(Calculator)
#
# while True:
#     print("1. Addition")
#     print("2. Subtraction")
#     print("3. Multiplication")
#     print("4. Division")
#     print("5. Exit")
#     choice=int(input("Enter your choice: "))
#     if choice==1:
#         Addition()
#     elif choice==2:
#         Subtraction()
#     elif choice==3:
#         Multiplication()
#     elif choice==4:
#         Division()
#
#     elif choice==5:
#         print("Thank you for using this program")
#         break
#     else:
#         print("Invalid choice")
# account = 1000
#
# def Deposit():
#     global account
#
#     amount = int(input("Enter amount: "))
#
#     if amount <= 0:
#         print("Invalid amount")
#     else:
#         account = account + amount
#         print("Deposit successful")
#         print("Balance:", account)
#
#
# def Withdraw():
#     global account
#
#     amount = int(input("Enter amount: "))
#
#     if amount <= 0:
#         print("Invalid amount")
#     elif amount > account:
#         print("Insufficient balance")
#     else:
#         account = account - amount
#         print("Withdrawal successful")
#         print("Balance:", account)
#
#
# def Show_Balance():
#     print("Your balance:", account)
#
#
# while True:
#     print("\n===== Bank Account =====")
#     print("1. Deposit")
#     print("2. Withdraw")
#     print("3. Show Balance")
#     print("4. Exit")
#
#     choice = input("Enter your choice: ")
#
#     if choice == "1":
#         Deposit()
#
#     elif choice == "2":
#         Withdraw()
#
#     elif choice == "3":
#         Show_Balance()
#
#     elif choice == "4":
#         print("Goodbye!")
#         break
#
#     else:
#         print("Invalid choice")
# inventory = {}
#
# def Add_Product():
#     name = input("Enter product name: ")
#     quantity = int(input("Enter quantity: "))
#
#     if quantity <= 0:
#         print("Invalid quantity")
#     else:
#         if name in inventory:
#             inventory[name] += quantity
#         else:
#             inventory[name] = quantity
#
#         print("Product added successfully")
#
#
# def Sell_Product():
#     name = input("Enter product name: ")
#
#     if name not in inventory:
#         print("Product not found")
#     else:
#         quantity = int(input("Enter quantity: "))
#
#         if quantity <= 0:
#             print("Invalid quantity")
#         elif quantity > inventory[name]:
#             print("Insufficient quantity")
#         else:
#             inventory[name] -= quantity
#             print("Product sold successfully")
#
#
# def Show_Inventory():
#     if len(inventory) == 0:
#         print("Inventory is empty")
#     else:
#         for name in inventory:
#             print(name, ":", inventory[name])
#
#
# while True:
#     print("\n===== Inventory System =====")
#     print("1. Add Product")
#     print("2. Sell Product")
#     print("3. Show Inventory")
#     print("4. Exit")
#
#     choice = input("Enter your choice: ")
#
#     if choice == "1":
#         Add_Product()
#
#     elif choice == "2":
#         Sell_Product()
#
#     elif choice == "3":
#         Show_Inventory()
#
#     elif choice == "4":
#         print("Goodbye!")
#         break
#
#     else:
#         print("Invalid choice")
# library={}
#
# def Add_Book():
#     name = input("Enter Book Name: ")
#     quantity = int(input("Enter the Quantity: "))
#     if quantity <= 0:
#      print("invaled quantity")
#     else:
#         if name not in library:
#             library[name]=quantity
#         else:
#             library[name] += quantity
#
#
# def Borrow_Book():
#     name = input("Enter Book Name: ")
#     quantity = int(input("Enter the Quantity: "))
#     if quantity <= 0:
#         print("invaled quantity")
#     else:
#         if name not in library:
#             print("invaled name")
#         elif   quantity > library[name]:
#             print("Invelad quantity ")
#         else:
#             library[name] -= quantity
# def Show_Books():
#     if len(library) == 0:
#         print("No Books")
#
#     else:
#         for name in library:
#           print(name ,"  ",library[name])
#
# while True:
#     print("1-Add_Book")
#     print("2-Borrow_Book")
#     print("3-Show_Books")
#     print("4-Exit")
#     choice = input("Enter your choice: ")
#     if choice == "1":
#         Add_Book()
#     elif choice == "2":
#         Borrow_Book()
#     elif choice == "3":
#         Show_Books()
#     elif choice == "4":
#         print("Goodbye")
#         break
#     else:
#         print("Invalid choice")
# Student={}
#
# def add_student():
#     name=input("Enter your name: ")
#     grade=int(input("Enter your grade: "))
#     if 0 > grade > 100:
#         print("Your grade is invalid")
#     else:
#         Student[name]=grade
#         print(Student)
#
# def update_student():
#     name=input("Enter your name: ")
#     new_grade = int(input("Enter your grade: "))
#     if name not in Student:
#         print("the student is not available")
#
#     elif 0 > new_grade >100 :
#         print("Your grade is invalid")
#     else:
#         Student[name] = new_grade
# def delete_student():
#     name=input("Enter your name: ")
#     if name not in Student[name]:
#         print("the student is not available")
#     else:
#         del Student[name]
#
# def Show_Average():
#     if len(Student) == 0:
#         print("No students available")
#     else:
#         total = 0
#         for name in Student:
#             total += Student[name]
#
#         average = total / len(Student)
#         print("Average:", average)
#
# def Show_student():
#     if len(Student) == 0:
#         print("The student is not available")
#     else:
#         print(Student)
#
# while True:
#     print("1. Add student")
#     print("2. Update student")
#     print("3. Delete student")
#     print("4. Show student")
#     print("5. Show Average")
#     print("5. Exit")
#
#     choice=int(input("Enter your choice: "))
#     if choice == 1:
#         add_student()
#     elif choice == 2:
#         update_student()
#     elif choice == 3:
#         delete_student()
#     elif choice == 4:
#         Show_student()
#     elif choice == 5:
#         Show_Average()
#     elif choice == 6:
#         print("Thank you for using this program")
#         break
#     else:
#         print("Invalid choice")
# Employee ={}
#
# def Add_Employee():
#     name = input("Enter Employee Name: ")
#     salary = int(input("Enter Salary: "))
#
#     if salary <= 0:
#         print("Invalid salary")
#
#     elif name in Employee:
#         print("Employee already exists")
#
#     else:
#         Employee[name] = salary
#         print("Employee added successfully")
#
#
# def Update_Salary():
#     name = input("Enter Employee Name: ")
#     new_salary = int(input("Enter Salary: "))
#     if new_salary <= 0:
#         print("Salary invaled")
#     elif name not in Employee:
#             print("Employee Name Error")
#     else :
#         Employee[name] = new_salary
#         print("Employee updated successfully")
#
# def Delete_Employee():
#     name = input("Enter Employee Name: ")
#     if name not in Employee:
#         print("Employee Name Error")
#     else :
#         del Employee[name]
#         print("Employee deleted successfully")
#
# def Show_Employees():
#     if len(Employee) == 0:
#         print("Employee is Empty")
#     else :
#         print(Employee)
#
# def Average_Salary():
#     if len(Employee) == 0:
#         print("Employee is Empty")
#     else :
#         total=0
#         for name in Employee:
#             total += Employee[name]
#         avarega=total/len(Employee)
#         print(avarega)
# while True:
#     print("1. Add Employee")
#     print("2. Update Employee")
#     print("3. Delete Employee")
#     print("4. Show Employees")
#     print("5. Average Salary")
#     print("6. Exit")
#     choice =int(input("Enter your choice :"))
#
#     if choice ==1:
#         Add_Employee()
#     elif choice ==2:
#         Update_Salary()
#     elif choice ==3:
#         Delete_Employee()
#     elif choice ==4:
#         Show_Employees()
#     elif choice ==5:
#         Average_Salary()
#     elif choice ==6:
#         print("Thank You for using this program")
#         break
#     else:
#         print("Invalid Choice")
# def greet(name=input("What is your name?")):
#     print("Hello, " + name + "!")
#
# greet()
from traceback import print_tb

# def add(a, b):
#     return a + b
#
# result = add(5, 3)
# print(result)
# def square(x):
#     return x ** 2
# result = square(7)
# print(result)
#
# def multiply(x,y):
#     return x*y
# result=multiply(6,4)
# print(result)
# def e():
#     print("Hello World")
#     name =input("Enter your name: ")
#     print("Hello " + name)
# e()
# name = "Islam"
#
# def hello():
#     age = 25
#     print(name)
#     print(age)
#
# hello()
#
# print(name)
# y=10
# def test():
#     x=5
#     print(x)
#     print(y)
# test()
# print(y)
# print(x)
#
# PASS_MARK = 50
#
# def calculate_average(mark1, mark2, mark3):
#     total = mark1 + mark2 + mark3
#     average = total / 3
#     return average
#
#
# def student_result(name="Student"):
#     mark1 = 80
#     mark2 = 70
#     mark3 = 90
#
#     average = calculate_average(mark1, mark2, mark3)
#
#     print("Student Name:", name)
#     print("Average:", average)
#
#     if average >= PASS_MARK:
#         print("Result: Passed")
#     else:
#         print("Result: Failed")
#
#
# student_result("Islam")
# student_result()
# DISCOUNT=0.10
# def calculate_total(price,quantity):
#
#     total=price*quantity
#     total2=total*DISCOUNT
#     lasttotal=total-total2
#     return lasttotal
# def print_order(product=input("Enter the name of product") ,price=int(input("Enter the price")),quantity=int(input("enter the quantity")),customer="Guest"):
#     totel2=calculate_total(price,quantity)
#     print(customer)
#     print(product)
#     print(quantity)
#     print(totel2)
#
#
# print_order("islam")
# print_order()
#
# class SmartLight:
#     def __init__(self):
#         self.is_on = False
#
#     def turn_on(self):
#         self.is_on = True
#
#
# kitchen_light = SmartLight()
#
# print(kitchen_light.is_on)
#
# kitchen_light.turn_on()
#
# print(kitchen_light.is_on)

# class SmartLight:
#     def __init__(self):
#         self.is_on = False
#
#     def turn_on(self):
#         self.is_on = True
#
#     def turn_off(self):
#         self.is_on = False
#
#
# kitchen_light = SmartLight()
#
# while True:
#     print("\n1 - Check Light")
#     print("2 - Turn On")
#     print("3 - Turn Off")
#     print("4 - Exit")
#
#     choose = input("Choose: ")
#
#     if choose == "1":
#         print(kitchen_light.is_on)
#
#     elif choose == "2":
#         kitchen_light.turn_on()
#         print("Light is ON")
#
#     elif choose == "3":
#         kitchen_light.turn_off()
#         print("Light is OFF")
#
#     elif choose == "4":
#         print("Goodbye")
#         break
#
#     else:
#         print("Invalid Choice")
# class door:
#     def __init__(self):
#        self.is_on = False
#
#     def turn_on(self):
#         self.is_on = True
#
#     def turn_off(self):
#         self.is_on = False
#
# door = door()
#
# while True:
#     print("1  - show state")
#     print("2  - turn on")
#     print("3  - turn off")
#     print("4  - Exit")
#
#     choice = input("Choice: ")
#     if choice == "1":
#         print(door.is_on)
#
#     elif choice == "2":
#         door.turn_on()
#         print("The door is now on")
#     elif choice == "3":
#         door.turn_off()
#         print("The door is now off")
#     elif choice == "4":
#         print("thank you")
#         break
#     else:
#         print("Please enter a valid choice")

#
# class Student:
#
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)
#
#
# student1 = Student("Ahmad", 23)
#
# student1.display()
# class Car:
#     def __init__(self,brand,model,year):
#         self.brand = brand
#         self.model = model
#         self.year = year
#     def display_info(self):
#         print("Brand:", self.brand)
#         print("Model:", self.model)
#         print("Year:", self.year)
# car1 = Car ("Toyota","Corolla",2015)
# car2 = Car("BMW","X5",2018)
# car3 =Car("mercedes","e63AMG","2023")
# car1.display_info()
# car2.display_info()
# car3.display_info()

# class student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#
#     def display(self):
#         print("Name :",self.name)
#         print("Age :",self.age)
#
# student1=student("James",18)
# student2=student("omar",23)
#
# student1.display()
# student2.display()

# class BankAccount:
#     def __init__(self,balance):
#         self.__balance=balance
#
#     def get_balance(self):
#         return self.__balance
#
#     def deposit(self,amount):
#         if amount <= 0:
#             print("sorry the amount less then 1")
#         else:
#             self.__balance += amount
#             print("deposit successful")
#
# account1=BankAccount(1000)
# account1.deposit(500)
# print("Current Balance:", account1.get_balance())

#
# class Student:
#     def __init__(self,name,grade):
#         self.name =name
#         self.__grade = grade
#
#     def get_grade(self):
#         return self.__grade
#     def set_grade(self,new_grade):
#         if 100>=new_grade>=0:
#             self.__grade = new_grade
#             print("Student : ",self.name)
#         else:
#             print("Invalid Grade")
#
# student1 =Student("islam",99)
# student1.set_grade(100)
# print(student1.get_grade())
# class Vehicle:
#     def __init__(self,brand):
#         self.brand = brand
#
#     def start(self):
#         print(self.brand)
# class Car(Vehicle):
#     def drive(self):
#         print("Car is driving")
#
# car1 =Car("Audi")
# car1.start()
# car1.drive()
# class Employee:
#     def work(self):
#         print("Employee is working")
#
# class Developer(Employee):
#     def work(self):
#         print("Developer is coding")
# class Teacher(Employee):
#     def work(self):
#         print("Teacher is teaching")
#
#
# developer1 =Developer()
# teacher1=Teacher()
# developer1.work()
# teacher1.work()
# from abc import ABC, abstractmethod
#
#
# class Animal(ABC):
#
#     @abstractmethod
#     def make_sound(self):
#         pass
#
#
# class Dog(Animal):
#
#     def make_sound(self):
#         print("Woof")
#
#
# class Cat(Animal):
#
#     def make_sound(self):
#         print("Meow")
#
#
# dog1 = Dog()
# cat1 = Cat()
#
# dog1.make_sound()
# cat1.make_sound()
# from abc import ABC,abstractmethod
# class Payment(ABC):
#     @abstractmethod
#     def pay(self):
#         pass
# class CreditCard(Payment):
#     def pay(self):
#         print("Credit Card Payment")
#
# class Cash(Payment):
#     def pay(self):
#         print("Cash Payment")
# creditcard1=CreditCard()
# cash1=Cash()
# cash1.pay()
# creditcard1.pay()
# class Task:
#     def __init__(self,title,description):
#
#         self.title = title
#         self.description = description
#         self.complete = False
#     def display_task(self):
#         print("Title :",self.title)
#         print("Description :",self.description)
#         print("complete :",self.complete)
#     def complete_task(self):
#         self.complete = True
#         print("Task Completed")
#
#
#
#
# # task1.display_task()
# # task2.display_task()
# # task1.complete_task()
# # task2.complete_task()
# tasks =[]
# task1= ("Study Python", "Learn OOP")
# task2= ("Practice Linux", "Learn Linux commands")
# tasks.append(task1)
# tasks.append(task2)
# for task in tasks:
#     task.display_task()
#     task.complete_task()
# class Book:
#     def __init__(self,title,author,price):
#         self.title = title
#         self.author = author
#         self.price = price
#     def display_info(self):
#         print("Title:",self.title)
#         print("Author:",self.author)
#         print("Price:",self.price)
# book1=Book("c++","code","4")
# book1.display_info()
#
# class Mobile:
#     def __init__(self, brand,model,price):
#         self.brand = brand
#         self.model = model
#         self.price = price
#     def display_info(self):
#         print("brand :",self.brand)
#         print("model :",self.model)
#         print("price :",self.price)
#
# modile1=Mobile("BMW","X5",20000)
# modile2=Mobile("BMW","X6",20000)
# modile3=Mobile("BMW","X7",20000)
# modile1.display_info()
# modile2.display_info()
# modile3.display_info()
# class Player:
#     def __init__(self,name,score):
#         self.name=name
#         self.__score=score
#
#     def get_score(self):
#         return self.__score
#     def set_score(self,new_score):
#
#         if 100>=new_score>=0:
#             self.__score=new_score
#         else:
#             print("Your score must be between 0 and 100")
#
# player1=Player(name="islam",score=100)
# print(player1.get_score())
# player1.set_score(99)
# print(player1.get_score())
# class Person:
#       def __init__(self, name, age):
#               self.name = name
#               self.age = age
#       def introduce(self):
#           print("your name is :",self.name)
#           print("your age is :",self.age)
#
#
# class teacher(Person):
#       def __init__(self,name,age,subject):
#           super().__init__(name,age)
#           self.subject = subject
#       def introduce(self):
#           print("your name is :",self.name)
#           print("your age is :",self.age)
#           print("your subject is :",self.subject)
#
# person1=Person("islam", 23)
# person1.introduce()
# person1=teacher("islam",23,"computer")
# person1.introduce()
# class Shape:
#     def area(self):
#         pass
#
# class Rectangle(Shape):
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width
#     def area(self):
#         area= self.length*self.width
#         print("the area is", area)
#
# class Circle(Shape):
#        def __init__(self,radius):
#            self.radius = radius
#        def area(self):
#            area=self.radius**2*3.14
#            print("The area of the circle is ",area)
#
#
# rectangle1 = Rectangle(10,10)
# circle1 =Circle(23)
# rectangle1.area()
# circle1.area()
# from abc import ABC, abstractmethod
#
# class Device(ABC):
#     def __init__(self, name):
#         self.name = name
#         self.is_on = False
#     @abstractmethod
#     def turn_on(self):
#         pass
#     @abstractmethod
#     def turn_off(self):
#         pass
# class AirConditioner(Device):
#     def __init__(self, name,temperature=24):
#         super().__init__(name)
#         self.temperature = temperature
#     def turn_on(self):
#         self.is_on = True
#         print(self.name ,"Turning on ")
#     def turn_off(self):
#         self.is_on = False
#         print(self.name ,"Turning off ")
#     def increase_temperature(self):
#         new_temperature = self.temperature + 1
#         if 30>=new_temperature>=16:
#             self.temperature = new_temperature
#         else :
#             print("the temperature not between 16 and 30")
#
#     def decrease_temperature(self):
#         new_temperature = self.temperature - 1
#         if 30 >= new_temperature >= 16:
#             self.temperature = new_temperature
#         else:
#             print("the temperature not between 16 and 30")
#
#
# device2=AirConditioner("laptop",20)
# device2.turn_off()
# device2.turn_on()
# device2.decrease_temperature()
# print(device2.temperature)
# device1 = AirConditioner("Samsung", 20)
# device1.turn_on()
# device1.increase_temperature()
# print(device1.is_on)
# print(device1.is_on)
# try:
#     age = int(input("Enter your age: "))
#     print("Your age is:", age)
#
# except ValueError:
#     print("Please enter a valid number")
#
# finally:
#     print("Finished")
# from task import Task
#
# task1 = Task("Study Python", "High")
#
# print(task1.title)
# print(task1.priority)
# from task import  Course
#
# try:
#     title=input("Enter your course title: ")
#     hours=int(input("Enter your course hours: "))
#
#     if 3 >= hours >= 1:
#         course1=Course(title,hours)
#         print("Your hours is", hours)
#         print("Your title is",title)
#     else:
#         print("the hours not between 3 and 1")
#
#
# except:
#     print("Invalid input")
#
# finally:
#     print("Goodbye")
# age : int=23
# name : str="islam"
#
# print (name)
# with open("notes.txt", "w") as file:
#     file.write("Hello Islam")
# with open("notes.txt", "r") as file:
#     content = file.read()
#     print(content)
#
# with open("notes.txt","r") as file:
#     r=file.read()
#     print(r)
# import json
# student={
#     "name":"islam",
#     "age":23,
#     "major": "Computer Science"
# }
# with open("student.json","w") as file:
#       json.dump(student,file)
#       print(student)
# with open("student.json","r") as file:
#      j=json.load(file)
#      print(j)
# import json
#
# class Task:
#     def __init__(self, name: str, priority: int):
#         self.name = name
#         self.priority = priority
#
#     def get_status(self) -> str:
#         if self.priority >= 3:
#             return "High"
#         else:
#             return "Low"
#
#
# def add_task() -> dict:
#     while True:
#         try:
#             name = input("Enter task name: ")
#             priority = int(input("Enter priority: "))
#
#             if 1 <= priority <= 5:
#                 task = Task(name, priority)
#
#                 return {
#                     "name": task.name,
#                     "priority": task.priority,
#                     "status": task.get_status()
#                 }
#             else:
#                 print("Enter a number from 1 to 5")
#
#         except ValueError:
#             print("Invalid input")
#
#
# tasks = []
#
# for i in range(3):
#     tasks.append(add_task())
#
#
# with open("tasks.json", "w") as file:
#     json.dump(tasks, file)
#
#
# with open("tasks.json", "r") as file:
#     data = json.load(file)
#
#     for task in data:
#         print(task["name"], "-", task["status"])
# import json
#
# class Expense:
#       def __init__(self,name: str, amount: int):
#           self.name = name
#           self.amount = amount
#       def  get_status(self):
#           if self.amount >= 20:
#               return ("High")
#           else:
#               return ("Low")
#
# def add_amount():
#     while True:
#         try:
#            name = input("Enter your name: ")
#            amount = int(input("Enter your amount: "))
#            expense = Expense(name, amount)
#            return {
#                "name": expense.name,
#                "amount":expense.amount,
#                "status": expense.get_status()
#            }
#         except:
#             print("Invalid input")
#
# expense=[]
#
# for i in range(3):
#     expense.append(add_amount())
#
# with open("expense.json","w")as file:
#     json.dump(expense,file)
#
# with open("expense.json","r")as file:
#     expense = json.load(file)
#     print(expense)
# import json
#
# class Product:
#     def __init__(self,name:str,price:int,quantity:int):
#         self.name = name
#         self.price = price
#         self.quantity = quantity
#
#     def total_price(self):
#         return self.price * self.quantity
#     def get_status(self):
#         if self.quantity>0:
#             return "in the stock"
#         else:
#             return "out of stock"
# def add_product():
#     while True:
#         try:
#             name = input("Enter product name: ")
#             price = int(input("Enter product price: "))
#             quantity = int(input("Enter product quantity: "))
#             if price < 0 or quantity < 0:
#                 print("Price and quantity cannot be negative")
#                 continue
#             product = Product(name, price, quantity)
#             return {
#                 "name":name,
#                 "price":price,
#                 "quantity":quantity,
#                 "total_price":product.total_price(),
#                 "status":product.get_status()
#             }
#         except:
#             print("please enter a valid input")
# product = []
# with open("products.json", "r") as f:
#     product = json.load(f)
# while True:
#     print("1 - Add product")
#     print("2 - Show products")
#     print("3 - save product")
#     print("4 - Exit")
#     choice =input("Enter your choice: ")
#     if choice == "1":
#         product.append(add_product())
#         print("Product added successfully!")
#
#     elif choice == "2":
#         for i in product:
#             print(i)
#     elif choice == "3":
#         with open("products.json","w") as f:
#                 json.dump(product,f)
#
#     elif choice == "4":
#         print("Exiting...")
#         break
#     else :
#         print("please enter a valid input")
import json
from avg import average

class Student:
    def __init__(self,name:str,grade:int):
        self.name = name
        self.grade = grade
    def get_grade(self):
        if 100>=self.grade>=50:
            return "pass"
        else:
            return "fail"
def add_student():
    while True:
        try:
            name = input("Enter Student Name: ")
            grade = int(input("Enter Student Grade: "))
            if  0>grade or grade>100:
                print("the grade is out of range")
                continue
            student1 = Student(name,grade)
            return {
                "name":student1.name,
                "grade":student1.grade,
                "get_grade":student1.get_grade()
            }
        except:
            print("Invalid Student Name")
def del_student():
    name = input("Enter Student Name: ")

    for i in student:
        if i["name"] == name:
            student.remove(i)
            print("Student deleted")
            return

    print("Student not found")
student = []
try:
    with open("student.json", "r") as f:
        student = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    student = []

while True:
       print("1 - Add Student")
       print("2 - Delete Student")
       print("3 - Show All Students")
       print("4 - Calculate Average")
       print("5 - Exit")
       choice = input("Enter your choice: ")
       if choice == "1":
           if len(student)<=5:
               student.append(add_student())
           else:
               print("student list is full")
       elif choice == "2":
           del_student()
       elif choice == "3":
           for i in student:
               print(i)
       elif choice == "4":
           print(average(student))
       elif choice == "5":
           with open("student.json", "w") as f:
               json.dump(student, f)
           print("Exit")
           break
       else:
           print("Invalid Choice")