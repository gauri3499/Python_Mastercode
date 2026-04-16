#Q2) write a python program that takes two integers from the user and prints
# - the sum of the numbers
# - the difference between the numbers
# - the product of the number

"""a=int(input("Enter the frist number : "))
b=int(input("Enter the second number : "))
c=a+b
print("Addition is :",c)
d=a-b
print("Difference is :",d)
e=a*b
print("Product is :",e)"""

#Q3)Write a pyhton program to calculate the simple interset formula.
"""principle=float(input("enter the your principle amount : "))
rate=float(input("Enetr rate of interset : "))
time=float(input("enetr your time : "))
simple_interset=(principle*rate*time)/100
print("simple interset :",simple_interset)"""

#Q4)Write a python program that asks the user for their frist name and last name and then print the full name in reverse order [last name frist,then frist name]
"""user=input("Enter your full name :")
u=user[0:12]#without reverse
print(u)
r=user[::-1]#with reverse
print(r)
v=" ".join(user.split()[::-1])#reverse word not a char
print(v)
#this another way print
print(user[-1:-12:-1])"""

#Q5)suppose Find and print data type of each variable
"""a=15
b=4.5
c="python"
d=True

print(type(a))
print(type(b))
print(type(c))
print(type(d))"""

#Q6)Write a pyhton program that asks the user for a sentence(string)and prints:
# - the sentence in lowercase

"""user1=input("Enter your sentence : ")
v=(user1.lower())
print(v)"""

# - the number of words in the sentences
"""s="python is easy"
count=len(s.split())#count in word
print(count)
count1=len(s)#count in char
print(count1)"""