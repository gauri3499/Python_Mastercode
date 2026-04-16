# Tuple:
""" - it is data type /data struture
    - it is represnted in () bracket
    - it is immutable
    - it is ordered
    - it stored duplicate value
    - it can store different data type"""

# for example:
t=(1,34,56,34,78,6,8,6,9,90)
print("min no. : ",min(t))
print("max no. : ",max(t))
print("sum of : ",sum(t))
coun=t.count(6)
print("count is : ",coun)
asce=sorted(t)
print("asc order : ",asce)
t2=sorted(t,reverse=True)
print(t2)

#convert tuple to list
t1=(1,2,34,56,78,9,0,5,7,3,4,5)
l=list(t1)
print(l)

#add element 
l.append(20)
print(l)

#extend mean many element add at the time
l2=[23,56,78]
l.extend(l2)
print(l)

#insert(add) element postion wise
l.insert(2,"z")
print(l)

#pop mean remove last element:
l.pop()
print(l)

# remove element in list(specific no. remove)
l.remove(2)
print(l)

# clear
l.clear()
print(l)

