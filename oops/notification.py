#ex- notification in phone and email
"""class mail:
    def __init__(self,mail_id):
        self.mail_id=mail_id
        
    def notifly(self):
        print("msg send from",self.mail_id)
class sms:
    def __init__(self, phone):
        self.phone=phone
    def notifly(self):
        print("msg send from  ",self.phone)  
l=[mail("gauri12@gmail.com"),sms(1236547890)]        
for i in l:
    i.notifly()"""

#using user input and choice of user

"""class mail:
    def __init__(self,mail_id):
        self.mail_id=mail_id
        
    def notifly(self,msg):
        print("msg send from",self.mail_id)
        print(msg)
class sms:
    def __init__(self, phone):
        self.phone=phone
    def notifly(self,msg):
        print("msg send from  ",self.phone)
        print(msg)
        
choice=input("Enter your choice mail/sms  :").lower()
if choice=="mail" or choice=="MAIL":
    c=mail("aBC@gmail.com")
elif choice=="sms" or choice=="SMS":
    c=sms(1234567890)
else:
    print("Something Error,Try again")    
c.notifly("transition done")  """


class pizza:
    def __init__(self,pizza_msg):
            self.pizza_msg=pizza_msg
                
    def prepare(self,msg) :
        print("Preapering Pizza",self.pizza_msg)
        print(msg) 

class burgar:
    def __init__(self,bug_msg):
        self.bug_msg=bug_msg
    def prepare(self,msg):
        print("preparing burgar",self.bug_msg)  
        print(msg)

choice=input("Enter your choice pizza/burgar : ")
if choice=="pizza":
    c=pizza("chieese pizza")
elif choice=="burgar":
    c=burgar("chice burgar")  

else:
    print("Wait for order")        
        
c.prepare("done order")