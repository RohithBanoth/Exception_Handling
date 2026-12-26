def calculate_order_total(product:dict):
    try:
        product_name=product["product_name"]
        price=float(product["price"])
        quantity=int(product["quantity"])
        if price<=0:
            raise ValueError("Price must be greater than zero")
        if quantity<=0:
            raise ValueError("Quantity must be greater than zero")
        total_amount=price*quantity
        return {
            "status":"success",
            "product_name":product_name,
            "total_amount":total_amount
        }
    except KeyError as e:
        return {"status":"failed","message":f"Missing field: {e}"}
    except ValueError as e:
        return {"status":"failed","message":str(e)}
    except TypeError as e:
        return {"status":"failed","message":str(e)}

product={"product_id":101,"product_name":"Laptop","price":50000,"quantity":2}
print(calculate_order_total(product))
product={"product_id":101,"product_name":"Laptop","quantity":2}
print(calculate_order_total(product))
product={"product_id":101,"product_name":"Laptop","price":"abc","quantity":2}
print(calculate_order_total(product))
product={"product_id":101,"product_name":"Laptop","price":50000,"quantity":-2}
print(calculate_order_total(product))
product={"product_id":101,"product_name":"Laptop","price":0,"quantity":2}
print(calculate_order_total(product))