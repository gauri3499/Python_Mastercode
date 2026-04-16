#Q2.Write a python program to take two numbers as input and display their sum,difference,product,and quotient.
user1=int(input("Enter 1st No : "))
user2=int(input("Enter 2nd No : "))
c=user1+user2
print("Addition is : ",c)
d=user1-user2
print("difference is : ",d)
e=user1*user2
print("product is : ",e)
f=user1/user2
print("quotient : ",f)
print("-----------------------------------------------------")
# Q3.Write a python program to swap two numbers (a)using a third variable ,and (b)without using a third variable.
# Q4.Take the length and width of a rectangle as input and calculate its area and perimeter using python
length=24
width=10
rec=length*width
print("Reactangle Area is : ",rec)
print("---------------------------------------------")

#Q5.Suppose:a=12 and b=5
#write python statements to display the result of:
  # Addition
  # Subtraction
  # Multiplication
  # Division
  # Floor Division
  # Modulus
  # Exponentitation

a=12
b=5
c=a+b
d=a-b
e=a*b
f=a/b
g=a//b
h=a%b
i=a**b
print("Addition is : ",c)
print("Subtraction is :",d)
print("Multiplication :",e)
print("Division :",f)
print("floor Division :",g)
print("Modulus :",h)
print("Exponentiation :",i)
print("-------------------------------------")

#Q6.Write a python program to ask the user for their name and age and then print the message.
name=input("Enter your name :")
age=input("Enter your age :")
print("Hello",name)
print(f"you are {age} years old : ")
print("----------------------------")

#Q7.Write a pyhton program to take a number as input and check whether it is even or odd using the modulus operator.
u1=int(input("Enter your no :"))
if u1%2==0:
    print("Even")
else:
    print("Odd")

#Q8. Write a python program to take the marks of subject from the user,calculate the total marks and percentage and display the result
a1=int(input("Enter your marks :"))
a2=int(input("Enter your marks :"))
a3=int(input("Enter your marks :"))
a4=int(input("Enter your marks :"))
a5=int(input("Enter your marks :"))
total=a1+a2+a3+a4+a5
print("Total_Marks :",total)
perc=total/5
print("Percentage :",perc)
print("--------------------------------------------")

#Q9.x=7 and y=3
#