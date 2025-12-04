#reverse without slicing
nums=[1,2,3,4,5,6]
rev=[]
for i in range(len(nums)-1,-1,-1):
    rev.append(nums[i])
print(rev)

#reverse with slicing
nu=[1,2,4,5,7,3]
revs=nu[::-1]
print(revs)