#Features of oops: 

#class : blueprint of object
#object : instance of class
#attributes : variable  called attribute
#method : function called method in class

#Static Method : work on logic or bulid the logic
class calculate:#this is class
    def add (a,b):
        c=a+b
        print(c)
    def sub (x,y):
        z=x-y
        print(z)
c=calculate#this is object
c.add(10,20)   
c.sub(20,10)     

#class Method : Work on common data for example student name ,teacher name  
#Example: 
class school:
    def student_info(Name,Age,Percentage):
        print(Name)
        print(Age)
        print(Percentage)
        
        
    def teacher_info(name,Age,Salary):
        print(name)
        print(Age)
        print(Salary) 

s=school 
s.student_info("Gauri",21,87) 
s.teacher_info("Shamal",45,67000)           


class school1:
    school_name="SSHS"
    def show(cls):
        print("school Name is ",cls.school_name)
s=school1()   
s.show()     

#or
class school1:
    school_name="SSHS"
    @classmethod
    def show(cls):
        print("school Name is ",cls.school_name)
s=school1   
s.show()

#instance method:
# - individual data work 

class school:
    school_name ="SPCOET School"
    def __init__(self,Name,Marks):
        self.Name =Name
        self.Marks=Marks

    def display(self):
        print("Name is :",self.Name)
        print("Marks is ",self.Marks)
    @classmethod
    def show(cls):
        print("School name : ",cls.school_name)
        
s=school("xyz",45)
s.display()
s.show()

#example :
class school:
    school2="spcoet"
    def __init__(self):
        self.name="Gauri"
        self.roll_no=101

    def display(self,age) :
        print("name is ",self.name)
        print("Roll No : ",self.roll_no) 
        print("Age is ",age)
    def show(cls):
        print("School name is :",cls.school2)
c=school()
c.display(20)
c.show()        



        


