# from abc import ABC ,abstractmethod
# class delivery(ABC):
#     def __init__(self):
#         pass
#     def dispaly(self):
#         pass

# class order(delivery):
#     def __init__(self,product,addres):
#         self.product=product
#         self.addres=addres
#     def dispaly(self):
#         print("product : ",self.product)
#         print("Address : ",self.addres)

# class instance(delivery):
#     def __init__(self,prize,min,name):
#         self.name=name
#         self.__prize=prize
#         self.min=min
#     def dispaly(self):
        
#         print(f"{self.name} take {self.__prize} order in {self.min}")
# class standared(delivery):
#     def __init__(self,prize,min,name):
#         self.name=name
#         self.__prize=prize
#         self.min=min
#     def dispaly(self):
        
#         print(f"{self.name} take {self.__prize} order in {self.min}")
# class express1(delivery):
#     def __init__(self,prize,min,name):
#         self.name=name
#         self.__prize=prize
#         self.min=min
#     def dispaly(self):
        
#         print(f"{self.name} take {self.__prize} order in {self.min}")

# o=[instance("300 RS","60min","Gauri Shinde"),standared("500 RS ","2day","Gauri"),express1("800RS","4day","Sakshi")]
# for i in o:
#         i.dispaly()
        
#claculate the distance and prize
# from abc import ABC ,abstractmethod
# class ola(ABC):
#     def __init__(self):
#         pass
#     def display(self):
#         pass

# place=input("Enter your place")
# dist=int(input("Enter your distances : "))
# class distance(ola):
#     if 10<=dist:
#         print("Rs 10")
#     elif 10>dist and  20<=dist:
#         print("RS 25")   
#     elif 20>dist and 40<=dist:
#         print("40Rs")  
#     elif 40>dist and 60<=dist:
#         print("80 RS")  
#     else:
#         print("120RS") 
# d=distance()        

#calculate the distances ola,auto,car
from abc import ABC ,abstractmethod
class book(ABC):
    def __init__(self):
        pass
    def display(self):
        pass
class ola(book) :
    def __init__(self,customer,dist,prize):
        self.customer=customer
        self.dist=dist
        self.prize=prize
    def display(self):
        print("================ola=====================")
        print("Customer name : ",self.customer)
        print("Distance : ",self.dist)
        print("Amount : ",self.prize)
class auto(book) :
    def __init__(self,customer,dist,prize):
        self.customer=customer
        self.dist=dist
        self.prize=prize
    def display(self):
        print("========================auto=====================")
        print("Customer name : ",self.customer)
        print("Distance : ",self.dist)
        print("Amount : ",self.prize)
class car(book) :
    def __init__(self,customer,dist,prize):
        self.customer=customer
        self.dist=dist
        self.prize=prize
    def display(self):
        print("=========================car===========================")
        print("Customer name : ",self.customer)
        print("Distance : ",self.dist)
        print("Amount : ",self.prize)

l=[ola("Gauri ","20km","100RS"),auto("gauri","20km","150RS"),car("Shreya ","20km","200RS")] 
for i in l:
    i.display()               







