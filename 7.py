def column_wise_sum(L1,L2):
    L=[]
    a=0
    while a<len(L1):
        L.append(L1[a]+L2[a])
        a=a+1

    print(L)
    return None

def extreme_columns(L1,L2):
    first_sum=L1[0]+L2[0]
    last_sum=L1[-1]+L2[-1]
    diff=first_sum-last_sum
    
    result=(first_sum,last_sum,diff)
    print(result)
    return None

def main():
    L1=list(map(int,input().split()))
    L2=list(map(int,input().split()))
    column_wise_sum(L1,L2)
    extreme_columns(L1,L2)

    return None

if __name__ == "__main__":
    main()

