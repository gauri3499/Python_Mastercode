#oops:stand for object oriented prohramming system
# - oops is concept to write the program into classes and object 
# - it make to code resuable
# 
# four pillers of oops:
# 1)inheritance:
    # Type:
    # - single
    # - multiple
    # - multilevel
    # - hierachal
    # - hybrid
# 2)encapsulation
# 3)polymorphism
# 4)abstrction 

#1)inheritances:
# - one class (child class) access the properties and method of other class(parent class)
# - not using repeated name class,paramter,and function
#this example using static method
"""class parent :
    def display(fname):
        print("father name is : ",fname)
class child(parent):
    def info(cname):
        print("Child name is : ",cname)

c=child
c.info("gauri")
c.display("Sunil") """           

#this example using intances method
"""class parent:
    def __init__(self,fname):
        self.fname=fname
    def display(self):
        print("Father name is :",self.fname) 
class child(parent):
    def __init__(self,cname,fname):#pass the paramter in parent class
        super().__init__(fname)#calling or acces method parent class #explicit method mean code write or manual code
        self.cname=cname
    def display1(self):
        print("Child name is : ",self.cname)
c=child("gauri","sunil")
c.display()#parent cha aahe dispaly
c.display1()#child cha aahe""" 

#example in school and student
"""class school:
    def __init__(self,sname,sadd,smail):
        self.sname=sname
        self.sadd=sadd
        self.smail=smail
    def info(self):
        print("School data ")
        print("School name is :",self.sname) 
        print("School address is : ",self.sadd)   
        print("Email : ",self.smail)
        print("-------------------")
class student(school):
    def __init__(self, sname, sadd, smail,name,age,per):
        super().__init__(sname, sadd, smail)
        self.name=name
        self.age=age
        self.per=per
    def sinfo(self)  :
        print("Student Data ")
        print("Sudent name : ",self.name)  
        print("age : ",self.age)
        print("per : ",self.per)
s=student("SSHS","Supe","shrishajihigh34@gmail.com","gauri Shinde",21,83.20)
s.info()
s.sinfo() """

#example in bank and customer
"""class bank:
    def __init__(self,bname,bbranch):
        self.bname=bname
        self.bbranch=bbranch
    def binfo(self):
        print("Bank data:")
        print("Bank_name : ",self.bname)
        print("Branch : ",self.bbranch)
        print("---------------------------------------------")
class customer(bank):
    def __init__(self,bname,bbranch,cname,cacc):
        super().__init__(bname,bbranch)  #access of bank class 
        self.cname=cname
        self.cacc=cacc
    def cinfo(self):
        print("Customer data :")
        print("Name : ",self.cname)
        print("Account No : ",self.cacc)
c=customer("Maharashatra bank","Supe","Rohit",123456789012)
c.binfo()
c.cinfo()"""     

#multiple inheritances example : 
# - multiple inhritances mean having multiple parent and one child
#using static method:
class father:
    def work_f(fname,fwork):
        print("Father Details :")
        print("Name : ",fname)
        print("Work :" ,fwork)
        print("-----------------------------------")
class monther:
    def work_m(mname,mwork):
        print("Monther Detail :")
        print("Name :",mname)
        print("Work : ",mwork)
        print("--------------------------------------")

class child(father,monther):
    def child(cname,ceducation):
        print("Child Detail :")
        print("Name : ",cname)
        print("Education : ",ceducation)  

c=child
c.work_f("xyz","farmer")
c.work_m("ABC","House wife") 
c.child("PQR","12th")

#using instances method :
class father:
    def __init__(self,fname,fwork):
        
        self.fname=fname
        self.fwork=fwork
    def display1(self):  
        print("Father Detail : ")  
        print("Name :",self.fname)
        print("Work :",self.fwork)
        print("--------------------------------")
class mother:
    def __init__(self,mname,mwork):
        self.mname=mname
        self.mwork=mwork
    def display2(self):
        print("Mother Detail :")
        print(self.mname)
        print(self.mwork)
        print("----------------------------------------")
class child(mother,father):
    def __init__(self,mname,mwork,fname,fwork,cname,cwork):
        mother.__init__(self,mname,mwork)   
        father.__init__(self,fname,fwork)  
        self.cname=cname
        self.cwork=cwork
    def display(self):
        print("child Detail :")
        print("Name : ",self.cname)  
        print("Work : ",self.cwork)   
c=child("XYZ","IT","ABC","DS","PQR","Computer Engg.")    
c.display1()
c.display2()
c.display()   

#Example multiple inheritances in intances method 
class camera:
    def __init__(self,cname,cuse):
        self.cname=cname
        self.cuse=cuse
    def display(self):
        print("Camera Detail :")
        print("CName : ",self.cname)
        print("Work : ",self.cuse)
        print("---------------------------------------")
class music:
    def __init__(self,mname,mwork):
        self.mname=mname
        self.mwork=mwork
    def display2(self):
        print("Music Detail :")
        print("Name : ",self.mname)
        print("Work :",self.mwork)
        print("------------------------------------------")
class mobile(camera,music):
    def __init__(self, cname, cuse,mname,mwork,smname,smfeature):
        camera.__init__(self,cname,cuse)#super().__init__(cname, cuse)this is another method
        music.__init__(self,mname,mwork)
        self.smname=smname
        self.smfeature=smfeature
    def display3(self):
        print("Moblie Detail : ")
        print("Name : ",self.smname)   
        print("Feature : ",self.smfeature) 
m=mobile("canon","photo clicking","saregam","listening","apple","HD photo ") 
m.display()
m.display2()
m.display3() 

class user:
    def __init__(self,uname,uemail):
        self.uname=uname
        self.uemail=uemail
    def display(self):
        print("User Input :")
        print(self.uname)
        print(self.uemail)
        print("----------------------------")    
class purchase:
    def __init__(self,product,price):
        self.product=product
        self.price=price
    def display2(self):
        print("Purchase Detail :")
        print("Product name :",self.product) 
        print("Price :",self .price)
        print("--------------------------------")   
class customer(user,purchase):  
    def __init__(self,uname,uemail,product,prize):
        user .__init__(self,uname,uemail)
        purchase .__init__(self,product,prize)
    def display3(self):
        print("Customer Detail : ") 
        print(self.uname)
        print(self.uemail)
        print("Product name :",self.product) 
        print("Price :",self .price)   
c=customer("Gauri Shinde","gauri70@gmail.com","laptop",51000) 
c.display() 
c.display2()
c.display3()

#name,std,per,sport


        

                

         


                


        
                 