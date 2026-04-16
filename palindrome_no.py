n=234
a=n//100
print(a)
b=(n//10)%10
print(b)
c=n%10
print(c)
palindrome=c*100+b*10+a
print(palindrome)
if palindrome==n:
    print("palindrome number")
else:
    print("not palindrome number")