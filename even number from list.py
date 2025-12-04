nums=[1,2,3,4,5,6,7,8]
even=[]
for i in nums:
    if i%2==0:
        even.append(i)
print(even)

nu=[1,2,3,5,6,7,8]
evens=[x for x in nu if x% 2==0]
print(evens)