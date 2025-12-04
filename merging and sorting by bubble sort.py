a =[1,7,3]
b=[2,9,4,6]
merge=a+b
# print(sorted(merge))
for i in range(len(merge)):
    for j in range(len(merge)-1):
        if merge[j]>merge[j+1]:
            merge[j],merge[j+1]=merge[j+1],merge[j]
print(merge)