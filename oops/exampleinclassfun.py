# #student marks calculate 
# class student:
#     def __init__(self,name):
#         self.std="10th"
#         self.name=name
#         print("Name : ",name)
#         print("Std : ",self.std)
       
        
#     def mark(self):
#         for i in range(3):
#             marks_sub1=int(input("Enter the marks Marathi: "))
#             marks_sub2=int(input("Enter the marks Hindi : "))
#             marks_sub3=int(input("Enter the marks English: "))
#             marks_sub4=int(input("Enter the marks Science: "))
#         marks_sub5=int(input("Enter the marks Math: "))
#         Total_Marks=marks_sub1+marks_sub2+marks_sub3+marks_sub4+marks_sub5
#         print("Total Marks : ",Total_Marks)
#         per=Total_Marks/5
#         print("Percentage : ",per)
#         if per>=80 and per<=100 :
#             print("Grade A ")
#         elif per>=60 and per<=80:
#             print("Grade B") 
#         elif per>=40 and per<=60:
#             print("Grade C ")
#         elif per>=35 and per<=40 : 
#             print("Pass")
#         else:
#             print("Fail")               
        
# s=student("Gauri Shinde") 
# s.mark() 

# class student:
   
#     def __init__(self,no_of_student,no_of_sub):
#         self.no_of_student=no_of_student
#         self.no_of_sub=no_of_sub

#     def per(self):
#         marks=[]
        
#         for i in range(1,self.no_of_student+1) :
#             name=input("Enter your name : ")
#             print(name) 
#             for i in range(1,self.no_of_sub+1):
#                 mark=int(input("Enter your marks"))
#                 marks.append(mark)
#             total=sum(marks)
#             per=total/5
#             print("total_marks : ",total)
#             print("% : ",per)
   
# s=student(4,5)
# s.per()

#Using dict
"""class student:
    def __init__(self,no_of_sub):
        self.no_of_sub=no_of_sub
        d={}
        
        for i in range(1,self.no_of_sub+1):
            sub=input("Enter your sub name:")
            marks=int(input("Enter your marks :"))
            d[sub]=marks
        for key,values in d.items():
            print(key,"=",values)
        total=sum(d.values())
        print("Total_marks:",total)
        per=total/len(d)
        print(per)
s=student(4)  
"""
class customer:
    def __init__(self,n):
        self.n=n
        d={}
        for i in range(1,self.n+1):
            product=input("Enter your product: ")
            prize=int(input("Enter your Prize : "))
            d[product]=prize
        for key,values in d.items():
            print(key,"=",values)
        total=sum(d.values())    
        print("total : ",total)
        discount=total*(25/100)
        print("discount : ",discount)
        total_prize=total-discount
        print("Total_prize : ",total_prize)
        
c=customer(3)            

        
  

   

        