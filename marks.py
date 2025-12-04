marks=int(input("enter a number:"))
if (marks>=0) and (marks<=49):
    print("fail")
elif (marks>=50) and (marks<=74):
    print("pass")
elif (marks>=75) and (marks<=99):
    print("good")
elif (marks==100):
    print("full")
else:
    print("invalid")