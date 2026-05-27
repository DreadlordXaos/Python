import csv

with open("products.csv","r",encoding="utf-8") as f:
    read=csv.DictReader(f)
    for data in read:
        product=data["product"]
        price=int(data["price"])
        discount_percent=int(data["discount_percent"])
        final_price=price-(price*(discount_percent/100))
        with open("discount_report.csv","a",newline="",encoding="utf-8") as g:
            fieldnames=["product","price","final_price"]
            final={"product":product,"price":price,"final_price":final_price}
            writer=csv.DictWriter(g,fieldnames=fieldnames)
            writer.writeheader()
            writer.writerow(final)
