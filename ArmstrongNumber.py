# n=153
# a=n//100
# print(a)

# b=(n//10)%10
# print(b)

# c=(n%10)
# print(c)

# Armstrong=a**3+b**3+c**3
# print(Armstrong)

# if Armstrong==n:
#     print("Armstrong Number")
# else:
#     print("Not Armstrong Number")    

n=1634
a=n//1000
print(a)
b=(n//100)%10
print(b)
c=(n//10)%10
print(c)
d=n%10
print(d)
armstron=a**4+b**4+c**4+d**4
print(armstron)
if armstron==n:
    print("Aremstrong Number")
else:
    print("Not Armstrong Number")