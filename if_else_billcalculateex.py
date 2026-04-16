unit=int(input("Enter your Unit : "))
bill=0
if unit>=0 and unit<=100:
   bill=unit*12
   print("unit is : ",unit)
   print("bill is : ",bill)
elif unit>=100 and unit<=200:
   bill=(100*5)+((unit-100)*7)
   print("Unit is : ",unit)
   print("bill is : ",bill)

elif unit>=200 and unit<=300:
   bill=(100*5)+(100*7)+((unit-200)*10) 
   print("Unit is : ",unit)
   print("bill is : ",bill)  

else:
  print("use new case")