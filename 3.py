def lst():
    num = list(map(int, input().split()))
    return num


def first_repeat_info(lst):
    for j in range(1, len(lst)):          
        for i in range(j):
            if lst[i] == lst[j]:
                return (lst[i], i, j)
    
    return None


def main():
    gg = lst()
    info = first_repeat_info(gg)
    
    if info:
        print(info)
    else:
        print("NO REPEAT")


if __name__ == "__main__":
    main()