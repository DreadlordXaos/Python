def num():
    lst=list(map(int,input().split()))
    return lst

def compressor(lst):
    final=[]
    
    for x in range(len(lst)):
        if x==0 or lst[x] != lst[x-1]:
            final.append(lst[x])
        
    print(final)

def main():
    lst=num()
    compressor(lst)

if __name__ =="__main__":
    main()