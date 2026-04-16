# string :
""" - it is data type
    - it is ordered data type
    - it is immutable data type
    - it is reperesent in ' '," ", "' '''.
    """

#slicing:mean find out which position element can be do
s="python is easy"
print(s[0])
print(s[0:6])
print(s[10:15])

print(s[10:15:2])# 2 mean gap of 2 in element
print(s[: :])#full string present

print(s[: : -1])
print(s[-14:-8])


#Create the string
s="pyTHon is EaSy"
#1)capitalize --> convert 1st letter capital other letter small
a=s.capitalize()
print(a)

#2)title --> it convert all string word 1st letter capital
a=s.title()
print("title " ,a)

#3)upper --> convert all letter into capital
c=s.upper()
print(c)

#4) --> convert all letter into capital
c=s.lower()
print(c)

#5)strip --> remove the space left and right
s="**I like pune**"
d=s.strip("*")#strip can remove *
print(d)

l="  i like supe  "
s=l.strip(" ")
print(s)

#6)rstrip --> right space remove
s=l.rstrip(" ")
print(s)

#7)lstrip --> left side space remove
s=l.lstrip(" ")
print(s)

#replace --> replace word to another word
s1="i like python,python is easy "
r=s1.replace("python","java")
print(r)

b=s1.replace("python","java",1)#1 mean ekacha pyhton repalce another not
print(b)

#find in word or element
c=s1.find("python")
print(c)

d=s1.find("java")#word madhe present nasel tar te ans -1 dete
print(d)

e=s1.index("i")
print(e)

"""f=s1.index("java")#prsent nasel tar error show karate output la
print(f)"""

#split is convet to list
g=s1.split()
print(g)

#join -->it is return orginal element
h=" ".join(g)
print(h)

#len
print(len(s1))

s2="python is programming lang. it can be use for data cleaning"
#isupper
print(s2.isupper())#isupper sagat all letter is capital ans is true 
#islower
print(s2.islower())

#isalpha
print("isalpha is false:",s2.isalpha())#space asel tar false aani space nasel tar true
  # or
s4="iamgauri"  
print("isalpha is true : ",s4.isalpha())  

print("isdigit is false:",s2.isdigit())#not int value in present ans is false
  # or
s3="90"
print("isdigit is true:",s3.isdigit())#ans is true because int value is present


#isalnum
print(s.isalnum())#isalnum mean alphanumber
s5="python123"
print(s5.isalnum())#present is no. and word ans is true

#startwith
print(s1.startswith("i"))#check the sentence start with i

#endwith
print(s5.endswith("123"))#check sentence end letter

#center
a1="python"
print(a1.center(10,"*"))

#ASCII no.
#1)chr find no. che aphabet no.
print(chr(65)) #65 is value A

#2)ord
print(ord("a"))#he find karat aphabet(small or capital) che no.
print(ord("Z"))

#count
print(s1.count("python"))