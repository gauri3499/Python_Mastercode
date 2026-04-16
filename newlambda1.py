from functools import reduce

# reduce example
l2=[1,2,3,4,5,5]
v=reduce(lambda a,b : a*b,l2)
print(v)