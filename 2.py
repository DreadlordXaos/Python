def lst():
    num=list(map(int,input().split()))
    return num

def split(lst):
    pos=[]
    neg=[]
    zero=[]
    for x in lst:
        if x > 0:
            pos.append(x)
        
        elif x < 0:
            neg.append(x)

        else:
            zero.append(x)
    
    print(f"{pos}\n{neg}\n{zero}")

    return pos,neg,zero

def merge(pos,neg,zero):
    merg=[]
    merg=neg+zero+pos
    print(merg)
    return

def main():
    lists=lst()
    pos,neg,zero = split(lists)
    merge(pos,neg,zero)
    return


if __name__ =="__main__":
    main()




        