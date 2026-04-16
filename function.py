#function :
# - function is block of code execute when we call
# Type of function
# - built in function --> all ready defined
# - user defined function --> programmer create function

#syntax
  # def function_name():#function declaration
  # code
  # function_name #call the function

#for example
def greet():
    print("Hello ,GM")
greet()#call the function name
greet()    

# name pass
def greet(name):
    print("hello,GM",name)
greet("gauri")   
greet("raj") 

#call function
a=10 #global variable 
def add():
    b=20 #local variable
    c=a+b
    print(c)
add()  

#variable type 
# - global variable
# - local variable

#function Argument:
# 1)positional argunment
# ex:
def add(a,b,c):
    d=a+b+c
    print(d)
add(10,20,30)  #all position value manadtory

#ex
"""def add(a,b,c):#all value can not write error is occur                           
    d=a+b+c
    print(d)
add(10,20)  """

# 2)default argunment 
def add(a,b,c=10):
    d=a+b+c
    print(d)
add(10,20)#by default c value genar aaahe

# 3)keyword argunment 

def info(name,sirname):
    print("my name is : ",name)
    print("my sirname is : ",sirname)
info(sirname="shinde",name="Gauri")   

# 4)* argunments -->multiple argunment can be pass

def add(*a):
    total=sum(a)
    print("sum is : ",total)
add(10,20,30,40) 

# using function 
def info(name,milk,choclate,sugar):
    def add(*a):
        total=sum(a)
        print("customer name is : ",name)
        print("total bill : ",total)
        
    add(20,30,50)  
info(name="Gauri",milk=20,choclate=30,sugar=50) 

# or 
def info(name,*a):
    total=sum(a)
    print(name)
    print("total : ",total)
info("Gauri",30,40,23) 

#student precentage calculate
def add(*a):
    total=sum(a)
    per=total/len(a)
    print("total marks : ",total)
    print("percentage : ",per)
add(78,89,56) 

#calculate 5 student marks
"""def add(n):#or def add(n,no_of_stu)
     for i in range(1,5):# or for i in range(1,n+1) or for i in range(1,no_of_stu)
        name=input("Enter your name : ")
        marks=[]
        for i in range(5):
            mark=int(input("Enter your marks : "))
            marks.append(mark)
            total=sum(marks)
            per=total/len(marks)
        print("Student 1 : ",name)
        print("total marks : ",total)
        print("per : ",per)
add(5) #add(3,5)  """

#customer go to petrol pump find the petrol in liter and total bill
"""def add(n): 
    for i in range(5):
        petrol=int(input("Enter your petrol in liter : "))
        
        for i in range(1,5):
            total=petrol*100
        print("bill : ",total)
              
add(5)      """

#or

"""def add(n):
    for i in range(1,n+1):
        petrol=int(input(f" enter your petrol in liter {i}" ))
        total=petrol*100
        print("bill:",total)
add(6)"""

#** keyword argument --> ans provide in dict
def info(**a):
    print(a)
info(name="gauri",age=20) 

#simple program marks calculate
def info(**a):
    print(a.values())#values mean only print value not key
info(name="gauri",math=50,science=67,hindi=78,english=77)

def per(name,**mark):
    total=sum(mark.values())
    perc=total/len(mark)
    print("Student name is : ",name)
    print("total marks : ",total)
    print("percentage is : ",perc)
per("gauri",math=90,marathi=89,hindi=67,english=56)  

# laptop shop buying product and calculate bill
"""def buy(name):
    print("Customer name : ",name)
    pr=[]
    
    for i in range(1,5):
        
        prod=input("Enter your product name : ")
        prize=int(input("Enter your prize : "))
        pr.append(prize)
        total=sum(pr)
        
    print("Total bill : ",total)
buy(name="Gauri Shinde")""" 

#or
def info_bill(name,**bill):
    print("Customer name is : ",name)
    for key,values in bill.items():
        print(key,"=",values)
        total=sum(bill.values())
info_bill(name="gauri",laptop=90000,mouse=2000) 

#user details
def info(**a):
    print("User Details")
    for key,values in a.items():
        print(key,"=",values)
    print("--------------")
info(name="Gauri",Email="gauri77@gmail.com",city="supe",age=20)    
info(name="Tejal",Email="tejal23@gmail.com",age=22)

#online order and calculate the bill
def order(name,**a):#a is dict names
    print("Order Detail")
    print("Customer Name : ",name)
    for key,values in a.items():
        total=sum(a.values())
        print(key,"=",values)    
    print("bill : ",total)
order(name="Gauri",jeans=700,Top=1000,curti=300)    


#Student marks and grade calculate
"""def stud_info(**a):
    
    for i in range(5):
        total=sum(a)
        per=total/len(a)
        if a>=35 and a<=40:
           
            
            print("pass",)
            print("Total marks : ",total)
            print("percentage : ",per)
        elif a>=40 and a<=60:
            print("Grade C")
        elif a>=60 and a<=85:
            print("Grade B")
        elif a>=85 and a<=100:
            print("Grade A")  
        else:
            print("Fail")              
stud_info(s1=89,s2=67,s3=66,s4=78,s5=83)    


"""
s1=90
s2=67
s3=78
per=(s1+s2+s3)/3
print("Percentage : ",per)
if per>=90 and per<=100:
    print("A")
elif per>=60 and per<90:
    print("B")
elif per>35 and per<60:
    print("C")
else:
    print("Fail")

#ATM
def atm(*a):

    for i in range(3):
        customer=int(input("Enter your money : ")) 
        passw=input("Enter your password : ")
        balance=50000
        password="gauri123"
        if  customer>=balance: 
            print("Transition error,insufficient balances")    
        elif password!=passw:
            print("wrong password")
            print("Try Again")
        elif customer>=500 and password==passw:
            remaining_bal=balance-customer
            print("remaining_bal : ",remaining_bal)
            print("windraw succesfully")  
            break
            
        else:
            print("insufficient balances") 
            
atm(3)  

#Calculate the bill hospital
def add(**a):
    total_bill=sum(a.values())
    print(a)
    print("Total bill : ",total_bill)
add(room=3000,lab=1000,medicine=4000)    
            
    



    
