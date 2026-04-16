# set :
"""
- it is data type
- it is represent in {} bracket
- it is mutable data type
- it is unordered data type.unordered data type mean not position fix or index
- it does not allow duplicate value
- it can store different data type """

set={2,45,67,2,89}
print(type(set))
print(set)
set.add(20)
set.add(34)
print(set)

#add multiple element we use update
set.update([3,2,4])
print(set)

# pass to variable
x=(34,6,7,8,9,90)
set.update(x)
print(set)

set.pop()#set madhe pop konate number delete karat
print(set)

set.remove(89)#specific number delete
print(set)

#set.remove("python")#error because this word not in list
#print(set)

set.discard("python")# discard mean ti value nasel tari error det nahi pan original value return karat
print(set)

set.add(40)
print(set)

set.update({56,78})
print(set)

set.pop()#pop frist element delete
print(set)

set.remove(7)#remove 7
print(set)

set.discard(90)#delete 90
print(set)

set.discard(900)#900 no. is not avaible in set discard canot error it can give original 
print(set)

