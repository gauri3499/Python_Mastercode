gender="female"
ticket="half"

gender="male"
ticket="full"
n=int(input("Enter your age"))
gender=input("Enter your gender")
tic=int(input("Enter your prize"))

if n>=5 and n<=12 :
    
    ticket=tic*(50/100)
    total_ticket=tic-ticket
    print("child : ",ticket)
    print("child are eligible in half ticket")
elif gender == "female"and  n>12 and n<60:
    ticket=tic*(50/100) 
    print("Female are eligible for half ticket")
    print("prize is :",ticket)


      
elif gender=="male" and n>=12 and n<=60:
    ticket=tic
    print("male",ticket)  

else:
     
    print("Full discount")     




