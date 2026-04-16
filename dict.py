#Dict --
# - it is data type
# - it mutable data type
# - it is ordered
# - it stored data in key value pair here key is unique and value canbe duplicate
# - it is represented in {}

#for example:
d={}
print(type(d))

#1)Frist method write to dict
d1={
    "Name" : "Gauri",
    "Age"  : 22,
    "grade" : "B"
}
print(d1)

#2)second method write dict
#or 
d2=dict(name="gauri",age=22)
print(d2)

#Accessing dict value
#1)frist way accessing value
print(d2["name"])

#2)second way accessing value
print(d2.get("age"))

#To add key and value
d2["city"]="pune"
print(d2)

#To update value
d1["grade"]="A"
print(d1)

#To pop value
d1.pop("Age")#delete the particular key
print(d1)
#or
del d2["city"]
print(d2)

#popitem
d1.popitem()#delete the last value
print(d1)

#clear
d2.clear()
print(d2)

#Create the dict employee
dic={
    "empolyee id" : "101",
    "empolyee name" : "gauri",
    "empolyee salary" : 78000
}
print(dic.keys())#only showing key
print(dic.values())#only showing values

print(dic.items())#list madhe both key and value betat

#nested dict-->eka dict atar dusari dict
s={
    "student1" : {"name":"gauri","age":22},
    "student2" : {"name":"sakshi","age":18},
    "student3" : {"name":"tejal","age":23}
}
print(s)

print(s["student1"] )#accessing value only specific key and all value print
print(s["student1"]["name"])# name in student1 ans gauri because it stored in student1

print(s["student2"]["age"])
