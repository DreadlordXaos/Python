def lst():
    num=list(map(int,input().split()))
    return num

def boundary_sums(lst):
    l=len(lst)
    if l <= 3:
        print(f"{lst}")
        return 
    else:
        newlist=[]
        newlist.append(lst[0])
        for i in range(1,l-1):
            newlist.append(lst[i-1]+lst[i+1])

        newlist.append(lst[l-1])
        print(f"{newlist}")
        return
    
def main():
    num=lst()
    boundary_sums(num)
    return None

if __name__=="__main__":
    main()

