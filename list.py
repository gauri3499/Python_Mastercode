# List:
# it is data type/data structure
# it is reprsented in [] 
# it store different data type int ,float,str(different mean heterogenous and same homogenus)
# it is mutable type (mutable mean change data we can do insert delete)
# it is ordered data type (ordered mean fixed indexing)
# it allow duplicate value.

"""l=[0,1,2,3,4,5,6,78,"a","b",9.0]
print(l)
print(type(l))"""

# List Function : 
# 1)To add element:
#  - append = at the element at last position

# for example
"""l=[1,2,34,56,78,1,1,"a","b"]
l.append(45)  # add elemnt to last position
print(l)"""

# ii)extend 
# for example
"""l1=[34,67,89]
l.extend(l1)
print(l)"""

#iii) insert: add the element position wise
"""l.insert(4,"python")
print(l)"""

#iv)pop:
# without index remove last is delete
"""l.pop() # randomly delete element
print(l)"""

# with index
"""l.pop(5)
print(l)"""

# particular elemnet delete in list using remove
"""l.remove("a")
print(l)"""

# find out index of given element
"""a=l.index(34)
print(a)"""

# to find element in given position
"""print(l[6])"""

# count  the element how many time it present in list 
"""c=l.count(1)
print("count is 1:  ",c)"""

#clear:
"""l.clear()# remove all element from list 
print(l)"""

# delete:

"""del l
print(l)"""

# find minimum no. from list
"""l2=[2,5,6,4,6,7,8,1,9]
print(min(l2))"""

# to find maximum no. from list 
"""print(max(l2))"""

# it given all element addition
#print(sum(l2))

# sorted 
"""x=sorted(l2)
print("Sorted list : ",x)# only ascending order can be sort
print("Original list : ",l2)"""

# sort
"""l2.sort()# sort in asecending order
print(l2)"""

#decending order
"""dec=[45,67,89,90,34,23]

dec.sort(reverse=True)
print("Decending order",dec)"""

# copy
dec=[67,89,90,77,56]
dec.copy()
print(dec)

#length
print("lenght is list ",len(dec))

#reverse
dec.reverse()
print(dec)