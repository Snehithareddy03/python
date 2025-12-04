list1=[1,2,2,3,5,6,8,2]
a=[]
for i in list1:
    if i not in a:
        a.append(i)
print(a)


arr=[1,2,2,3,5,6,7]
for i in arr:
    if arr.count(i)==1:
        print(i,end=" ")
        
list1=[1,2,2,5,6,6,6,8]
for i in set(list1):
    if list1.count(i)>1:
        print(i)


list1 = [1,2,2,5,6,6,6,8]
most_repeated = max(set(list1), key=list1.count)
print(most_repeated)
