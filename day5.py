#reverse a list
# list1=[1,2,3,4,5]
# list1.reverse()
# print(list1)

#check for palindromic list
# list1=[1,2,3,2,1]
# if list1==list1[::-1]:
#     print("palindrome list")
# else:
#     print("it's not palnidrome list")    

#find common element in two list
# list1=[1,2,3,4,5]
# list2=[3,4,6,7,8]
# common=[]
# for i in list1:
#     if i in list2:
#         common.append(i)
# print(common)        


##########python object oriented programming############

# class student:
#     roll_no=6
#     def studentData(self):
#         print("student information")
# obj=student()
# print(obj.roll_no)
# obj.studentData()       


# class Demo:
#     def __init__(self):
#         print("I am a constructor")

#     def msg(self):
#         print("hello class!")
# obj1 = Demo()     
# #print(obj1)
# obj2=Demo()
# obj1.msg()
# obj2.msg()

# class Hod:
#     def __init__(self):
#         self.name='siya dalvi'
#         self.age=21
#         self.empid=2005
#     def info(self):
#         print("my name is:",self.name)
#         print("my age is:",self.age)
#         print("my emp id",self.empid)
# obj=Hod()
# obj.info()            

# class Hod:
#     def __init__(self,name,age,rollno):
#         self.name=name
#         self.age=age
#         self.rollno=rollno
#     def show(self):
#         print("name:",self.name)
#         print("age:",self.age)
#         print("rollno:",self.rollno)
# obj=Hod('siya dalvi',21,6)
# obj.show()  


# class New:
#     def __init__(self):
#         self.a=10
# obj1=New()        
# obj2=New() 
# obj3=New()
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)
# obj1.a=20
# print()
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)
            


# class Student:
#     def __init__(self):
#         self.s_name ="siya"
#         self.s_rollno =101

#     def getdata(self):
#         self.s_mb =2828282828

# obj = Student()
# obj.getdata()
# del obj.s_mb
# obj.s_branch ="ce"
# print(obj.__dict__)



# class new:
#     a=10
#     def __init__(self):
#         self.name="siya"
# obj1=new()
# obj2=new()
# obj3=new()
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)
# new.a=50
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)


# import sys

# class CRUD:
#     def __init__(self):
#         print("Student Management System")
#         self.StudentId = []
#         self.StudentName = []
#         self.StudentRollNo = []
#         self.StudentCity = []

#     # ADD
#     def addStudent(self):
#         self.StudentId.append(input("Enter Student ID: "))
#         self.StudentName.append(input("Enter Student Name: "))
#         self.StudentRollNo.append(input("Enter Student RollNo: "))
#         self.StudentCity.append(input("Enter Student City: "))
#         print("Student Added Successfully\n")

    
#     def displayStudent(self):
#         print("\nStudent Records:")
#         for i in range(len(self.StudentId)):
#             print(self.StudentId[i], self.StudentName[i],
#                   self.StudentRollNo[i], self.StudentCity[i])

    
#     def deleteStudent(self):
#         sid = input("Enter Student ID to delete: ")
#         if sid in self.StudentId:
#             index = self.StudentId.index(sid)
#             self.StudentId.pop(index)
#             self.StudentName.pop(index)
#             self.StudentRollNo.pop(index)
#             self.StudentCity.pop(index)
#             print("Student Deleted Successfully\n")
#         else:
#             print("Student Not Found\n")


#     def updateStudent(self):
#         sid = input("Enter Student ID to update: ")
#         if sid in self.StudentId:
#             index = self.StudentId.index(sid)
#             self.StudentName[index] = input("Enter New Name: ")
#             self.StudentRollNo[index] = input("Enter New RollNo: ")
#             self.StudentCity[index] = input("Enter New City: ")
#             print("Student Updated Successfully\n")
#         else:
#             print("Student Not Found\n")



# obj = CRUD()

# while True:
#     print("\n1. Add Student")
#     print("2. Display Student")
#     print("3. Delete Student")
#     print("4. Update Student")
#     print("5. Exit")

#     ch = int(input("Enter your choice: "))

#     if ch == 1:
#         obj.addStudent()
#     elif ch == 2:
#         obj.displayStudent()
#     elif ch == 3:
#         obj.deleteStudent()
#     elif ch == 4:
#         obj.updateStudent()
#     elif ch == 5:
#         print("Thank You!")
#         sys.exit()
#     else:
#         print("Invalid Choice")



# class student:
#     def __init__(self,name,rollno,mob):
#         self.name=name
#         self.rollno=rollno
#         self.mob=mob
#     def display(self):
#         print(self.name,"",self.rollno,"",self.mob)
# stud=student("siya",101,9403816085)
# stud.display()



# class student:
#     @staticmethod
#     def get_personal_detail(firstname,lastname):
#         print("your personal details=",firstname,lastname)
#     @staticmethod
#     def contact_detail(mobile_no,rollno):
#         print("your contact detail=",mobile_no,rollno)
# student.get_personal_detail("siya","dalvi")
# student.contact_detail(9403816085,1001)            

#inheritance
# -extending property from one class to another class called inheritance
# -directly we are geeting here reusability concept
# *base class=a class which inherits its property to another is called base class or parent class
# *derived class=a class in which properties are inherited called as derived class or child class
#-types of inherits:
# 1.single inheritance
# 2.multilevel inheritance
# 3.multiple inheritance

# class college:
#     def college_name(self):
#         print("modern college")
# class student(college):
#     def student_info(self):
#         print("name= siya dalvi")  
#         print("branch= Ce")      
# obj=student()
# obj.college_name()
# obj.student_info()        

# class college:
#     def college_name(self):
#         print("YBIT")
# class student(college):
#     def student_info(self):
#         print("name= siya dalvi")  
#         print("branch= Ce")
# class exam(student):
#     def subject(self):
#         print("subject1=mc")
#         print("subject2=cc")
#         print("subject3=spcc")
#         print("subject4=ai")
# obj=exam()
# obj.college_name()
# obj.student_info()
# obj.subject()


# class subjmarks:
#     math=int(input("enter paper marks of math="))
#     de=int(input("enter de marks:"))
#     c=int(input("enter c  marks:"))
#     english=int(input("enter english marks:"))
# class practmarks:
#     cpract=int(input("enter  practical marks of c language:"))
# class result(subjmarks,practmarks):
#     def total(self):
#         if self.math>=40 and self.de>=40 and self.c>=40 and self.english>=40 and self.cpract>=20:
#             print("pass")
#         else:
#             print("fail")
# obj=result()
# obj.total()




#polymorphism
# -polymorphism means having many forms
# -we can define polymorphism as the ability of a message to be displayed in more than one forms
# -eg:a person in real world can perform many task at a time like at the same time can watch tv,can eat food,can receive a callable
# -in c++ there are two types of polymorphism
# 1.compiletime polymorphism(function overloading)
# 2.Runtime polymorphism(function overriding)

# class priciple:
#     def role(self):
#         print("i am managing all activity of college")
# class dean:
#     def role(self):
#         print("dean= i am decision taking person")
# class hod:
#     def role(self):
#         print("hod=i have responsibility of teacher and student")
# class faculty:
#     def role(self):
#         print("faculty= i have to complete syllabus successfully")
# def func(obj):
#     obj.role()
# campus=[priciple(),dean(),hod(),faculty()]
# for obj in campus:
#     func(obj)                    


# -python does not support method overloading and construction overloading

# class arithmetic:
#     def add(self,a):
#         print(a)
#     def add(self,a,b):
#         print(a+b)
#     def add(self,a,b,c):
#         print(a+b+c)
# obj=arithmetic()
# obj.add(10)
# obj.add(10,20)
# obj.add(1,2,3)         


# class arithmetic:
#     def add(self,a=None,b=None,c=None):
#         if a!=None and b!=None:
#             print(a+b)
#         elif a!=None and b!=None and c!=None:
#             print(a+b+c)
#         else:
#             print("enter atleast two argument")
# obj=arithmetic()
# obj.add(10)
# obj.add(10,20)
# obj.add(1,2,3)                    



# class arithmetic:
#     def __init__(self):
#         print("there is no argument")
#     def __init__(self,a):
#         print("passing one argument")
#     def __init__(self,a,b):
#         print("passing two argument")
# obj=arithmetic()
# obj=arithmetic(10)
# obj=arithmetic(2,2)        

#-overiding support python
# -method overloading(parent and child relationship must be there)

# class Rbi:
#     def home_loan(self):
#         print("home loan=7.5")
#     def carloan(self):
#         print("car loan 8%")
# class Sbi(Rbi):
#     def home_loan(self):
#         print("sbi provide home loan=6.5%")
#         super().home_loan()
# obj=Sbi()
# obj.home_loan()



# class father:
#     def __init__(self):
#         print("father=i am allready at breakfast table")
# class child(father):
#     def __init__(self):
#         print("child= i will be late for breakfast")
#         #super().__init__()        
# obj=child()


                               
















