#without using built in function
nums=[1,2,3,4,5,2,3,5,6,7,1]
unique=[]
for i in nums:
    if i not in unique:
        unique.append(i)
print(unique)

#using set 
nu=[1,2,2,3,4,2,4,5]
print(list(set(nums)))