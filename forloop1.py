#gauri name 10 time using loop
# for i in range(5):
    
#     print("gauri")

# name=input("enter your name : ")
# print("Frist name is : ",name)

# father_name=input("Enter your father name : ")
# print("Middle name is : ",father_name)

# sirname=input("Enter your sirname : ")
# print("last name : ",sirname)

# print("Full Name : " ,name,father_name,sirname)

# for i in range(0,50):
#     if i%3==0:
#         print(i)


# password='gauri2004'
# amount=int(input("Enter your amount : "))
# passw=input("Enter your password : ")

# if amount>=500 and  passw==password:
#     print("Windraw successfully")
# elif passw!=password :
#     print("Wrong Password")   
    
    
# else:
#     print("low balance")  

#without using range keyword access the element
l1=[10,20,33,45,5,6,7]
for i in l1:
    print(i)
l="python"
for i in  l:
    print(i)  

#print the Hello World 10 times
a="Hello World"
for i in range(10):
    print(a)

#even odd using list 
l2=[12,3,45,67,89,0,2,22]
even=[]
odd=[]
for i in l2:
    if i%2==0:
        even.append(i)
        
    else:
        odd.append(i)
print("even",even)
print("odd:",odd)
    
 # positive negative sepearate list
l3=[-1,-3,-7,0,89,67,-8,45,55] 
positive=[]
negative=[]
for i in l3:
    if i>=0:
        positive.append(i)

    else:
        negative.append(i)
print("positive : ",positive)
print("negative : ",negative) 

l4=["a","b","C","G","i","O","q"]
capital_letter=[]
small_letter=[]
for i in l4:
    if i.isupper():
        capital_letter.append(i)
    else:
        small_letter.append(i)
print("capital_letter : ",capital_letter)
print("lower_letter : ",small_letter)            


word="education"


vowelcount=0
not_vowel_count=0

for i in word:
    if i in 'aeiou':
        vowelcount=vowelcount+1

    else:
        not_vowel_count=not_vowel_count+1
print("vowel : ",vowelcount) 
print("not vowel : ",not_vowel_count)   