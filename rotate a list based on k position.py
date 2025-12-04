nums=[1,2,3,4,5,6,7,8]
k = int(input())
rotate=[]
for i in range(k,len(nums)):
    rotate.append(nums[i])
for i in range(0,k):
    rotate.append(nums[i])
print(rotate)