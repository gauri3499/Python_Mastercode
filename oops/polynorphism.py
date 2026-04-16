#polymorphism:having same method name but different behaviour 

class circle:
    def area(r):
        a=3.14*r**2
        print("area of circle is ",a)
class square:
    def area(s):
        a=s*s
        print("area of square ",a)
c=circle
c.area(4)
s=square
s.area(5)  

#1) Method Overriding : runtime error
class parent:
    def info(pname):
        print("parent name is : ",pname)
class child(parent):
    def info(cname)   :
        print("child name is :",cname)
c=child
c.info("gauri")
c.info("Abc")  

#2)Method Overloading : python does not support method overloading directly it can be archived by default arg or *arg

class calculate :
    def add(a=0,b=0,c=0):
        d=a+b+c
        print(d)
c=calculate
c.add(23,56) #by default       
c.add(3)

class math:
    def add(*a):
        e=sum(a)
        print(e)
m=math
m.add(12,3) #using * argunment       

#Example of Payment :without __init__
"""amount=int(input("Enter your Amount :"))
class payment :
    def pay(self,amount):
        print("Payment Processing ")
class UPI (payment):
    def pay(self,amount):
        print(f" {amount} payment done by upi")
class Netbacking(payment):
    def pay(self,amount):
        print(f" {amount} payment done by netbacking ")

l=[UPI(),Netbacking()]
for i in l:
    i.pay(amount)#pass the element
"""

#polynorphism using same function name  and method using with __init__
class payment1:
    def __init__(self,amount):
        self.amount=amount
        
    def display(self):
        print("payment processing")

class upi(payment1):
    def __init__(self, amount):
        self.amount=amount
    def display(self):
        print("payment done by upi",self.amount)

class netbacking1(payment1):
    def __init__(self, amount):
        self.amount=amount
    def display(self):
        
        print(f"{self.amount} payment done by netbacking")

l=[upi(100),netbacking1(120)]#it is create the list in object and pass element
for i in l:
    i.display()        

