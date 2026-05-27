def division_report(a,b):
    q=a//b
    r=a%b
    return(q,r)

def rebild_number(report,b):
    q=report
    d=b*q[0]+q[1]
    return d

def main():
    a=int(input("enter a number:"))
    b=int(input("Enter another number:"))
    report=division_report(a,b)
    result=rebild_number(report,b)
    print(result)
    if a==result:
        print("Correct")
    else:
        print("Incorrect")
    
    return None

if __name__ =="__main__":
    main()
     

