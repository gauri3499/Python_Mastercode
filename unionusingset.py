a={1,2,3,4}
b={3,4,5,6}

#Union
print(a.union(b))
# or 
print("union :",a|b)


# Intersection:
print("intersction : " ,a.intersection(b))#both set output is common element can be return
 # or
print(a&b)

#Difference 
print("difference : " ,a.difference(b))#compare a to b and output is a value is not avaible for b it return value a
   # or
print("difference : ",a-b)   

#symmentric_difference
print("symmentric difference : ",a.symmetric_difference(b))#difference in a and b
  #or
print("symmentric difference :",a^b)

#issubset:a issubset of b mean a set present in b not present b output is false
print("issubset : ",a.issubset(b))

print({1,2}.issubset({1,2,3,4}))#output is true because a is prasent in b

#issuperset:
print("issuperset b is not present a: ",a.issuperset(b))#b set present a ans is true and not present ans false

print("issuperset  b is present a:",({1,2,3,4,5,6}.issuperset({1,2,3})))

#isdisjiont mean not common element present in set
print("isdisjiont : ",a.isdisjoint(b))
print("isdisjiont :",({1,2,3,4}.isdisjoint({7,8,9,0})))

#clear:
print(a.clear())
 # or 
s=a.clear()
print(s)

