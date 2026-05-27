def center_relation(inpt):
    m=0
    l=len(inpt)
    sum_left=0
    sum_right=0
    if l%2==0:
        m=1
    if m==0:
        middle=l//2
        mid=inpt[middle]
        for i in range (0,middle):
            sum_left=sum_left+inpt[i]
        
        for i in range(middle+1,l):
            sum_right=sum_right+inpt[i]
        return(mid,sum_left,sum_right)
    
    if m==1:
        first_middle=l//2-1
        second_middle=l//2
        first_mid=inpt[first_middle]
        second_mid=inpt[second_middle]
        for i in range(0,first_middle+1):
            sum_left=sum_left+inpt[i]
        
        for i in range(second_middle,l):
            sum_right=sum_right+inpt[i]

        return(first_mid,second_mid,sum_left,sum_right)


def main():
    inpt=tuple(map(int,input().split()))
    result=center_relation(inpt)
    print(result)


if __name__ == "__main__":
    main()