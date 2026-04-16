# # # if else condition
# a=30
# b=20
# if a>b:
#     print("a is greater than b")
# else:
#     print("a is less than b")

age=int(input("Enter your Age : "))
if age>=18:
    print("Eligible for voting")
else:
    print("not eligible for voting")

# #pass Fail:
# # Marks=int(input("Enter your marks : "))    
# # if Marks>=35:
# #     print("Pass")
# # else:
# #     print("Fail")    

# # #Even Odd:
# # Number=int(input("Enter your Number : "))
# # if Number % 2 == 0:
# #     print("Even")
# # else:
# #     print("Odd")

# # # find Negative Positive Number:
# # Num=int(input("Enter the your Number"))
# # if Num>=0:
# #     print("Positive")
# # else:
# #     print("Negative")

# s1=56
# s2=12
# s3=91
# total=s1+s2+s3
# percen=total/3
# print(percen)
# if percen>=90:
#     print("A")
# elif percen>=70:
#     print("B")
# elif percen>=40:
#     print("c")

# else:
#     print("Fail") 


# #100 unit 5RS more than 7rs
# unit=int(input("Enter your Unit : "))
# bill=0
# if unit>=0 and unit<=100:
#    bill=unit*5
#    print("unit is : ",unit)
#    print("bill is : ",bill)
# elif unit>=100 and unit<=200:
#    bill=(100*5)+((unit-100)*7)
#    print("Unit is : ",unit)
#    print("bill is : ",bill)

# elif unit>=200 and unit<=300:
#    bill=(100*5)+(100*7)+((unit-200)*10) 
#    print("Unit is : ",unit)
#    print("bill is : ",bill)  

# else:
#    print("use new case")

# #basic salary , pf,  
# Salary=int(input("Enter your Salary : "))

# if Salary>=50000:
#     PF=Salary*(12/100)# pf mean provident fund, 12% cut main salary tun
#     print("PF is : ",PF)
#     bonus=Salary*(20/100)
#     total_amount=(Salary+bonus)-PF
    
#     print("Bonus Is : ",bonus)
#     print("Total Salary = ",total_amount)

# elif Salary>30000 and Salary<50000:
#     PF=Salary*(12/100)
#     print("PF is : ",PF)
#     bonus=Salary*(10/100)
#     total_amount=(Salary+bonus)-PF
#     print("Bonus Is : ",bonus)
#     print("Total Salary = ",total_amount)

# else:
#     PF=Salary*(12/100)
#     print("PF is : ",PF)
#     bonus=Salary*(5/100)
#     total_amount=(Salary+bonus)-PF
#     print("Bonus Is : ",bonus)
#     print("Total Salary = ",total_amount)


# s1=90
# s2=67
# s3=78
# per=(s1+s2+s3)/3
# print("Percentage : ",per)
# if per>=90 and per<=100:
#     print("A")
# elif per>=60 and per<90:
#     print("B")
# elif per>35 and per<60:
#     print("C")
# else:
#     print("Fail")        

# s1=90
# s2=12
# s3=78
# if s1<=35 or s2<=35 or s3<=35:

#     print("Fail")
       
# else:    
#      per=(s1+s2+s3)/3
#      print("Percentage : ",per)
#      if per>=90 and per<=100:
#          print("A")
#      elif per>=60 and per<90:
#          print("B")
#      elif per>35 and per<60:
#          print("C")
     

# temparture
# temp=int(input("Enter you temp : "))
# if temp>=20 and temp<=30:
#     print("Normal Temparatur")  
# elif temp<=0:
#     print("cold")          
# else:
#     print("Hot")

#customer discount > 1000 discount 10%
cust=int(input("Enter your prize : "))
if cust>=5000:
    dis=cust*(25/100)
    print("Discount is : ",dis)
    Total=cust-dis
    print("Total_amount",Total)
    
elif cust>=1000 and cust<=5000:
    dis=cust*(10/100)
    print("Discount is : ",dis)
    Total=cust-dis
    print("Total_amount",Total)

else:  
    tot=cust
    print("Total_Amount = ",cust)

# 1 to 50 madil number print kar

