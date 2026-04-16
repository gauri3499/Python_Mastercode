# #lamda function :

# """
#  - it is a single line/short function
#  - it is ananomous function .#it mean kahihi nav nasane
#  - it is tempory function store in variable
#  - it is defined by using lambda keyword
#  - no use of return statement
#  """
# #syntax:
#  # lamabda argunment:expression
#  #argument can be one or more but expression is only one

#example:addition program
x=lambda a,b :(a+b)
print(x(2,4))

# #subtraction 
# y=lambda a,b :(a-b)
# print(y(4,6))

# #multiplication
# z=lambda x,y:(x*y)
# print(z(6,9))

# #division
# a=lambda x,y:(x/y)
# print(a(3,2))

# #for loop using and lambda using 2 cha table
# b=(lambda a:[i*2 for i in a])
# print(b([1,2,3,4,5,6,7,8,9,10]))#range pass karu shakat nahi manun list pass karayachi 

# #power 
# b=(lambda a:[i**2 for i in a])
# print(b([1,2,3,4,5,6,7,8,9,10]))

# filter he condition even ki odd aahe te pass karat
# l1=[11,21,3,4,5,6,7,8]
# d=(list(filter(lambda x:x%2==0,l1)))
# print(d)


# map he even odd no.display karat nahi true or false dete condition nusar ans dete
# l1=[11,21,3,4,5,6,7,8]
# d=(list(map(lambda x:x%2==0,l1)))
# print(d)

# power of no. 
# l1=[11,21,3,4,5,6,7,8]
# d=(list(map(lambda x:x**3,l1)))
# print(d)

from functools import reduce
l2=[1,2,3,4,5,5]
v=reduce(lambda a,b : a*b,l2)
print(v)


# v=list(map(lambda a,b : a*b,range(1,6)))
# print(v)




