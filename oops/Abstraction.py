# Abstraction :Hiding the internal details

from abc import ABC,abstractmethod
class vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
    @abstractmethod
    def stop(self):
        pass
class manular(vehicle):
    def start(self):
        print("Start car by key")  
    def stop(self):
        print("Stop the Car")    
class automatic(vehicle):
    def start(self):
        print("car Start by press button ") 
    def stop(self):
        print("stop the car ")    

m=manular()
m.start()
m.stop()
a=automatic()
a.start()  
a.stop()              

print("=========================================")
#ATM Example :
from abc import ABC,abstractmethod
class payment(ABC):
    def pay(self):
    
        pass
class upi(payment):    
    def pay(self):
        print("Payment Succesfully by UPI")
class netbacking(payment):
    def pay(self):
        print("Payment done by netbacking")

u=upi()
u.pay()        
n=netbacking()
n.pay()

