try:
    product={"name":"Laptop","price":50000,"quantity":None}
    price=product["price"]
    quantity=product["quantity"]
    total=price*quantity
    print("Total amount:",total)
except KeyError as e:
    print("Missing product field:",e)
except TypeError as e:
    print("Invalid datatype:",e)
print("Program completed")