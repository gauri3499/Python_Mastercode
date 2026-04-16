#constructor:
#type :
#1)default constructor mean by default call
class school:
    def __init__(self):
        self.name="Gauri"
        self.age=21
        print(self.name)
        print(self.age)
s=school()        

#2)paramezied constructor :it mean pass the parameter
class school:
    def __init__(self,name,rollno):
        self.name=name
        self.rollno=rollno
        print("student name is : ",name)
        print("Roll no : ",rollno)
s=school("Gauri",201)

#3)non-paramezied constructor
class school:
    def __init__(self):
        self.name="sakshi"
        self.age=21
        
s=school()
print(s.name) 
print(s.age)


class company:
    def __init__(self,name,age,salary):#self using two or more acess in another 
        self.company="IBM"
        self.department="IT"
        self.name=name
        self.age=age
        self.salary=salary
        print(self.company)
        print(self.department)
        print(name)
        print(age)
        print(salary)
c=company("Gauri shinde",21,80000)

class bank:
    
    def __init__(self,name,account_no):
        self.bank_balance=80000
        self.branch="Supa"
        print(self.branch)
        self.name=name
        self.account_no=account_no
        print("Customer Name :",name)
        print("Account no. : ",account_no)

    def add_amount(self,deposit):
        self.deposit=deposit
        print("deposit : ",deposit)
        self.bank_balance=self.bank_balance+self.deposit
        print("Total_Balance : ",self.bank_balance)  

    def display(self):
        withdraw_amount=int(input("Enter your amount : ")) 
        if withdraw_amount>=self.bank_balance:
            print("invalid balances")
        elif withdraw_amount>=0 :
            self.bank_balance=self.bank_balance-withdraw_amount
            print(self.bank_balance)
            print("Withdraw Succesfully")     
        else:
            print("Try again")  
    

       
c=bank("gauri Shinde",123456789012)
c.add_amount(10000)
c.display()




