def build_stock_summary(entries):
    stock={}
    for entry in entries:
        item,qty=entry.split(":")
        qty=int(qty)
        if item in stock:
            stock[item]+=qty
        else:
            stock[item]=qty
    
    return stock


def max_stock_item(stock):
    max_qty=max(stock.values())
    result=set()
    for item in stock:
        if stock[item]==max_qty:
            result.add(item)

    return result    

def main():
    inpt=input().strip()
    entries=inpt.split(",")
    stock=build_stock_summary(entries)
    print(stock)
    print(max_stock_item(stock))
    return

if __name__ == "__main__":
    main()
