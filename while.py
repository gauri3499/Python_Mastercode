#while loop:
#To execute a block of code repetly until condition become true

#syntax:
  #assign value 
  #while condition
  #code
  #increment/decrement


#for example
a=1
while a<=5:
    print(a)
    a+=1#without this it can be execute infinite time

#example 2 table
a=1
while a<=10:
    print("2 table : ",a*2)
    a+=1    

#user input table
"""table=int(input("Enter your number : "))
a=1
while a<=10:
    print(a*table)
    a+=1"""

"""a=10
while a>=1:
    print(a)
    a=a-1#decremeant"""
    
# a=1
# counts=0
# while a<=15:
#     counts=counts+a
#     a+=1
# print(counts)   

#Factorial program 
"""a=1
fact=1
n=int(input("enter your number : "))
while a<=n:
    fact=fact*a
    a+=1
print(fact)"""

#break 
a=1
while a<15:
    if a==5:
        break
    print(a)
    a+=1

#continue
a=0
while a<=15:
    a+=1
    if a==5:
        continue
    print(a)   
    
     
        
  

