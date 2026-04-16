password="gauri2004"


for i in range(3):
        passw=input("enter your password : ")
        if passw==password:
           print("login Succesfully")
           break
        else:
            print("invalid password")  
            print("try again",i+1)
             
