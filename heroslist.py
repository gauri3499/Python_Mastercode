# create list in heros name and apply different keyword
heros=["Akshay","salaman khan","sharukha","varun","siddhant"] 
heros.append("mahesh")#adding element in last position
print(heros)

heros.extend(["raju","ajay","amir khan"])
print("extend : ",heros)

heros.insert(2,"tiger")#position wise insert
print(heros)

heros.pop(3)#pop element in position
print(heros)

heros.remove("raju")
print(heros)

i=heros.index("tiger")
print(i)

c=heros.count("tiger")
print(c)

heros.clear()
print(heros)