x = int(input("enter the no of data u wan to enter:"))
data=[]
while x > 0:
    data.append(input())
    x=x-1

for i in data:
    check_list=list(i.split())
    if len(check_list) != 4:
        print("Invalid length for square")
        continue

    if len(set(check_list))==1:
        print("Yes")

    else:
        print("No")





