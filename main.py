from pathlib import Path
import json
DATA_FILE=Path("inventory.json")

def low_stock_alert(test_products):
    for product in test_products:
        if product["quantity"]<=product["min_stock"]:
            print("Warning")
            print(f"Product:{product["name"]}")
            print(f"By quantity:{product["quantity"]}")
            print(f"And min_stock:{product["min_stock"]}")
            print("Is going to the end!")
def increase_id(next_id):
    next_id+=1
    return next_id
def increase_stock(test_products,number,target_id):
    if number<=0:
        print("Number must be greater than zero!")
        return None
    for product in test_products:
        if product["id"]==target_id:
            product["quantity"]+=number
            return product
    return None
def decrease_stock(test_products,number,target_id):
    if number<=0:
        print("Number must be greater than zero!")
        return
    for product in test_products:
        if target_id==product["id"]:
            if number>product["quantity"]:
                print("Number can not be greater than product's quantity!")
                return
            product["quantity"]-=number
            return product
    print("Product not found!")
    return None
def search_products(test_products, target_id):
    for product in test_products:
        if product["id"] == target_id:
            return product

    return None
test_products = [
    {"id": 1, "name": "Keyboard"
,"price":1400,"quantity":76,"min_stock":3},
    {"id": 4, "name": "Mouse"
,"price":900,"quantity":54,"min_stock":4}
]
if DATA_FILE.exists():
    with open(DATA_FILE,"r") as file:
        test_products=json.load(file)
next_id=1
for product in test_products:
    if product["id"]>=next_id:
        next_id=product["id"]+1

def search_product_by_name(test_products, target_name):
    target_name = target_name.strip().lower()

    for product in test_products:
        if product["name"].strip().lower() == target_name:
            return product

    return None

def add_product(test_products,next_id):
    name = input("Enter product name: ").strip()
    if name == "":
        print("Product name cannot be empty.")
        return
    elif name.isdigit():
        print("Please Enter name!")
        return
    else:
        existing_product = search_product_by_name(test_products, name)

        if existing_product is not None:
            print(f"Product already exists with ID {existing_product['id']}.")
            return
        else:
            print("Product name is available.")
            try:
                price = int(input("Enter product price: "))
            except ValueError:
                print("Invalid price. Please enter a number.")
                return

            if price <= 0:
                print("Price must be greater than zero.")
                return
            try:
                quantity=int(input("Please enter quantity:"))
            except ValueError:
                print("Invalid number!")
                return
            if quantity<=0:
                print("Quantity must be greater than zero!")
                return
            try:
                min_stock=int(input("Please enter minimum stock:"))
            except ValueError:
                print("Invalid number")
                return
            if min_stock>=0:
                print("Min_stock:",min_stock)
            else:
                print("minimum stock must be zero or greater than zero!")
                return
            print("Valid price:", price)
            print("Valid quantity:",quantity)
    new_product={"id":next_id,"name":name,"price":price,"quantity":quantity,"min_stock":min_stock}
    test_products.append(new_product)
    next_id=increase_id(next_id)
    return next_id

def show_products(test_products):
    if not test_products:
        print("No products found!")
    else:
        for product in test_products:
            print("Name:",product["name"])
            print("ID:",product["id"])
            if "price" in product:
                print("Price:",product["price"])
            if "quantity" in product:
                print("Quantity:",product["quantity"])
            if "min_stock" in product:
                print("Min_stock:",product["min_stock"])
            print("-------")
while True:
    print("1-Add product")
    print("2-Search product by id")
    print("3-Show product")
    print("4-Search product by name")
    print("5-Increase stock")
    print("6-Decrease stock")
    print("7-Exit")
    choice=input("Please enter opinion:")
    if choice=="1":
        result=add_product(test_products,next_id)
        if result is not None:
            next_id=result
            print("Saved")
            low_stock_alert(test_products)
            with open(DATA_FILE,"w") as file:
                json.dump(test_products,file,ensure_ascii=False,indent=4)
        else:
            print("Product has not saved!")
    elif choice=="2":
        try:
            target_id=int(input("Enter your product's Id:"))
        except ValueError:
            print("Invalid number")
            continue
        found_product=search_products(test_products,target_id)
        if found_product is None:
            print("Product not found!")
            continue
        else:
            print(found_product)
    elif choice=="3":
        show_products(test_products)
        continue
    elif choice=="4":
        target_name=input("Please enter your product name:").strip()
        if target_name=="":
            print("Product name can not be empty!")
            continue
        result=search_product_by_name(test_products,target_name)
        if result is None:
            print("Product not found!")
            continue
        else:
            print(result)
    elif choice=="5":
        try:
            number=int(input("How much do you want to increase?"))
        except ValueError:
            print("Invalid number!")
            continue
        if number<=0:
            print("Number must be greater than zero!")
            continue
        try:
            target_id=int(input("Please enter your product's id:"))
        except ValueError:
            print("Invalid number!")
            continue
        updated_product=increase_stock(test_products,number,target_id)
        if updated_product is None:
            print("Update failed!")
            continue
        print("Update quantity:",updated_product["quantity"])
        low_stock_alert(test_products)
        with open(DATA_FILE,"w") as file:
            json.dump(test_products,file,ensure_ascii=False,indent=4)
    elif choice=="6":
        try:
            number=int(input("How much you want decrease?"))
        except ValueError:
            print("Invalid Number!")
            continue
        try:
            target_id=int(input("Enter your product's id:"))
        except ValueError:
            print("Invalid number")
            continue
        update_product=decrease_stock(test_products,number,target_id)
        if update_product is None:
            continue
        print("Update product:",update_product["quantity"])
        low_stock_alert(test_products)
        with open(DATA_FILE,"w") as file:
            json.dump(test_products,file,ensure_ascii=False,indent=4)
    elif choice=="7":
        break
    else:
        print("Please choice list's number!")
        continue
