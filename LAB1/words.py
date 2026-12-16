s=input("Enter the sentence : ")
word=s.split()
count={}
for i in word :
    if i in count :
        count[i]+=1
    else :
        count[i]=1
print("The frequency of each character is : ", count)