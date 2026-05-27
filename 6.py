def fact(x):
    if x ==0 or x==1:
        return 1
    y=x
    while x !=1:
        x=x-1
        y=y*x
    return y

def digit_fact_sum(a):
    c=a
    sum=0
    while c!=0:
        d=c %10
        sum=sum+fact(d)
        c = c // 10
    
    return sum


def main():
    a=int(input())
    b=int(input())
    result = False
    for i in range(a,b):
        sum=digit_fact_sum(i)
        if sum == i :
            result = True
            print(i)
    
    if result == False:
        print("None")
    return None

if __name__ == "__main__":
    main()