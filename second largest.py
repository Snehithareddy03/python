lis=[1,2,22,78,96,83,54]
largest=second=float('-inf')
for i in lis:
    if i >largest:
        second=largest
        largest=i
    elif i > second and i != largest:
        second = i
print(second)