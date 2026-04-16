#Encapusalation :
#Hiding or  secure important information
# three type :
     # 1)public
     # 2)protected
     # 3)private


# private is not run in directly
# class company:
#     def __init__(self,name,dept,salary):
#         self.name=name #public
#         self._dept=dept #Protected
#         self.__salary=salary#private
         

# c=company("Gauri","IT",80000)

# print("name : ",c.name)
# print("Dept : ",c._dept)
# print("salary : ",c.__salary) # private is not run in directly it can be use getter & setter method it mean function new acess it 


# run directly using getter & setter method
class company:
    def __init__(self,name,dept,salary):
        self.name=name #public
        self._dept=dept #Protected
        self.__salary=salary#private

    def display(self):
        print("name : ",self.name)
        print("Dept : ",self._dept)
        print("salary : ",self.__salary)     
         

c=company("Gauri","IT",80000)
c.display()

#example : student 
class student:
    def __init__(self,name,std,mark):
        self.name=name
        self._std=std
        self.__mark=mark
    def display2(self):
        print("Name : ",self.name)
        print("Std : ",self._std)
        print("Mark : ",self.__mark)  
s=student("Gauri","10th",87)
s.display2()  

print("---------------------------------------------------------------------")
# example - Bank 
class bank:
    def __init__(self,name,Acno):
        self.name=name #public
        self._Acno=Acno #protected
        self.__balance=10000 # private
    def deposit(self,amount):
        self.amount=amount
        self.__balance=self.__balance+amount
        print("Name : ",self.name)    
        print("Account_No : ",self._Acno)
        print("Deposit : ",self.amount)
        print("balance : ",self.__balance)
    def withdraw(self,withd_amount):
        self.withd_amount=withd_amount
        print("Withdraw Amount : ",withd_amount)
        self.__balance=self.__balance-self.withd_amount
        print("Total balances : ",self.__balance)    

b=bank("Gauri",123434)
b.deposit(5000) 
b.withdraw(500)       
    
print("=================================================================")
class empoy_salary:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def old_salary(self):
        print("Name : ",self.name)
        print("Old Salary : ",self.salary)
    def increase_salary1(self,increase_salary):
        self.increase_salary=increase_salary
        increase_salary=self.salary+self.increase_salary
        print("increase_salary : ",self.increase_salary)
        print("Total Salary : ",increase_salary)

e=empoy_salary("Gauri",25000)
e.old_salary()
e.increase_salary1(5000)    

print("====================================================================")
#ATM
class ATM :
    def __init__(self,name,balances):
        self.name=name
        self.__balances=balances
        self.__pin="gauri123"
        print("User Name : ",self.name)
    def display(self):
        print("PIN : ",self.__pin)
        print("Balances : ",self.__balances)
        
    def deposit1(self,deposit):
        self.deposit=deposit
        print("Deposit : ",self.deposit)
        self.__balances=self.__balances+self.deposit
        print("Total balances : ",self.__balances)
    def withdraw (self):
        pinn=input("Enter Your Pin :")
        if self.__pin==pinn:
            
            print("Pin is match withdraw the amount")
            withd_amount=int(input("Enter Your Amount : "))
            
            print("Withdraw Amount : ",withd_amount)  
            self.__balances=self.__balances-withd_amount
            print("Total Amount ",self.__balances)

        else:
            print("invalid pin")    
        



a=ATM("Gauri Shinde",45000)
a.display()
a.deposit1(500)
a.withdraw()   
       
