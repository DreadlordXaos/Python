def tuple_block(L):
    rem_0=[]
    rem_1=[]
    rem_2=[]
    for i in L:
        value = i % 3
        if value == 0:
            rem_0.append(i)
        elif value == 1:
            rem_1.append(i)
        elif value == 2:
            rem_2.append(i)

    final_0=tuple(rem_0)
    final_1=tuple(rem_1)
    final_2=tuple(rem_2)

    print(f"{final_0}\n{final_1}\n{final_2}")

    return None

def main():
    L = list(map(int,input().split()))
    tuple_block(L)

    return None

if __name__ == "__main__":
    main()
        