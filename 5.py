def lst():
    L=list(map(int,input().split()))
    return L

def unique_in_order(L):
    unique_list=[]
    for i in L:
        if L.count(i)==1:
            unique_list.append(i)

    print(unique_list)
    return None


def repeat_in_order(L):
    repeat_list=[]
    for i in L:
        if L.count(i)>1 and i not in repeat_list:
            repeat_list.append(i)
    
    print(repeat_list)
    return None

def main():
    L=lst()
    unique_in_order(L)
    repeat_in_order(L)
    return None

if __name__ =="__main__":
    main()







