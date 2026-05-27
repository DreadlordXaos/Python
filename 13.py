def build_purchase_record(blocks):
    record={}
    for data in blocks:
        name,item,qty=data.split("-")
        qty=int(qty)
        if name not in record:
            record[name]={}
        if item in record[name]:
            record[name][item]+=qty
        else:
            record[name][item]=qty
        
    print(record)    
    return record


def customer_total_record(record):
    result={}
    for data in record:
        result[data]=sum(record[data].values())
    
    print(result)
    return 



def main():
    blocks=input().strip().split()
    record=build_purchase_record(blocks)
    customer_total_record(record)
    return

if __name__=="__main__":
    main()
    
