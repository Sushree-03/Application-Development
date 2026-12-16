nums=[10, 5, 8, 3, 9]
largest=nums[0]
second=-1
for i in nums:
    if i>largest:
        second=largest
        largest=i
    elif i>second and i!=largest:
        second=i
print("The second largest number is:", second)
