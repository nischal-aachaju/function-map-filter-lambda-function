"""10. Develop a Python program for managing product inventory using a dictionary
stored in a list.
1. Initialize inventory as a list of dictionaries: [{'name': 'Laptop', 'price': 50000,
'quantity': 5}]
2. Menu options:
 Add new product (name, price, quantity)
 View all products in a formatted table
 Update product details (by product name)
 Delete a product
 Calculate total inventory value
 Exit
 3. Ensure price and quantity are positive numbers
 4. Prevent duplicate product names
 5. Show confirmation messages for all operations
"""

dictionaries= [{'name': 'Laptop', 'price': 50000,'quantity': 5},{'name': 'PC', 'price': 100000,'quantity': 3}]  

def add():
    name=input("Enter name of product: ")
    for i in range(len(dictionaries)):

        if name in dictionaries[i]["name"]:
            print("already exist")
            return 
    price=int(input("Enter price: "))
    quantity=int(input("Enter quantity: "))
    
    if price<0 :
        print("Price is less then 0")
        price=int(input("Enter price: "))
                    
    elif quantity <0:
        print("Quantity is less then 0")
        quantity=int(input("Enter quantity: "))
        
    dictionaries.append({"name":name,"price":price,"quantity":quantity})
    print(f"New product: {name} is added succesfully ✅")
     
def view():
    for i in dictionaries:
        print("------Item---------")
        for j,k in i.items():
            print(f"| {j} : {k} ")
        print()
        
def update():
    product=input("Enter product name: ")
    for items in dictionaries:
        if product in items["name"]:
            print("Yes it is available")
            price=int(input("Enter new price: "))
            quantity=int(input("Enter new quantity: "))
            items["price"]=price
            items["quantity"]=quantity
            print("Succesfully updated ✅")
        
    print("No such product available")   

def delete():
    product=input("Enter name of product")
    i=0
    for items in dictionaries:
        
        if product in items["name"]:
            dictionaries.pop(i)
            print(f"{product} removed ✅")
            
        else:
            print("Product not available ❌")
        i+=1

def inventry_value():
    total=0
    for items in dictionaries:
        total+=items["price"]
    print(f"total value: {total}")

def exit():
    print("Exit ")

print("""
     Menu options:
1) Add new product (name, price, quantity)
2) View all products in a formatted table
3) Update product details (by product name)
4) Delete a product
5) Calculate total inventory value
6) Exit
      """)

while True:
    chooes=int(input("Enter choice : "))
    
    if chooes==1:
        add()
    elif chooes==2:
        view()

    elif chooes==3:
        update()
    elif chooes==4:
        delete()
    elif chooes==5:
        inventry_value()

    elif chooes==6:
        exit()
        break
    else:
        print("invalid input")