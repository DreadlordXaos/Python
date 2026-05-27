def longest_end_match(T):
    max_k=0
    for k in range(1,len(T)//2+1):
        if T[:k] == T[-k:]:
            max_k=k
    print(max_k)

    return None

def main():
    T=tuple(map(int,input().split()))
    longest_end_match(T)

    return None

if __name__ == "__main__":
    main()