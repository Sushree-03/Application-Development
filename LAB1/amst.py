n=int(input("Enter the number : "))
temp=n
sum=0
length=len(str(n))
while temp>0 :
    r=temp%10
    sum=sum+r**length
    temp=temp//10
if sum==n :
    print("The number is an Armstrong number")
else :
    print("The number is not an Armstrong number")    
