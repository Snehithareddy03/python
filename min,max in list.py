#without using built in function
nums=[1,6,7,3,2,5,9,10,15,0]
s=0
mx=nums[0]
mn=nums[0]
for i in nums:
    s+=i
    if i>mx:
        mx=i
    if i<mn:
        mn=i
print(s,mx,mn)

#using built in function
nu=[1,2,3,56,7,8,9]
print(sum(nu))
print(max(nu))
print(min(nu))