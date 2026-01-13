'''11. Build a contact management system using nested data structures.
1. Initialize contacts as: [{'name': ’Ram kc’, 'phone': '9801234567', 'email':
'ram@email.com'}]
2. Menu features:
 Add contact (name, phone, email)
 Display all contacts
 Search contact by name
 Update contact information
 Delete contact
 Sort contacts alphabetically
 Exit
3. Validate phone number format (10 digits)
4. Validate email format (contains @ and.)
5. Prevent duplicate contacts.'''


contacts=[{'name': 'Ram kc', 'phone': '9801234567', 'email':'ram@email.com'},{'name': 'Nischal', 'phone': '9817332190', 'email':'nischal@email.com'}]
contacts.sort(key=lambda x: x['name'].lower())

def phone_num_validate(phone):
    if phone.isdigit() and len(phone)==10:
        return "valid"
    else:
        return "invalid"
    
def email_validate(email):
     if ("@" in email and "."  in email):
            return "valid"
    
def add_contact():
    phone=input("Enter number :")
    if phone.isdigit() and len(phone)==10:
        for i in range(len(contacts)):
            if phone in contacts[i]["phone"]:
                print("User number already exist 😒")
                return 
            
        name=input("Enter name")
        email=input("Enter email")
        if ("@" not in email or "." not in email):
            print("Invalid Email ❌")
            return
        contacts.append({"name":name, "phone":phone, "email":email}) 
        print("Contact added succesfully ✅")
        
    else:
        print("invalid number")
        return
 
def view_contact():
    print("----Contact list----")
    for i in range(len(contacts)):
        print("-------------------------------")
        for j ,k in contacts[i].items():
            print(f"| {j} : {k}")
            
def search_contact_name():
    name=input("enter name")
    found=False
    for i in range(len(contacts)):
        if name in contacts[i]["name"]:
            print(f"{contacts[i]["name"]} {contacts[i]["phone"]} {contacts[i]["email"]}")
            found=True
            break
    if not found:
        print("name not found")
             
def update_contact():
    name=input("Enter name")
    found=False
    for i in range(len(contacts)):
        if name in contacts[i]["name"]:
            contacts[i]["name"]=input("Enter new name")
            while True:
                num=input("Enter new phone")
                validate= phone_num_validate(num)
                if validate=="valid":
                    contacts[i]["phone"]=num
                    break
                else:
                    print("invalid number ")
                         
            while True:
                email=input("Enter new email")
                valid=email_validate(email)
                if valid=="valid":
                    contacts[i]["email"]=email
                    break
                else:
                    print("Invali email")
            found=True
            break
    
    if not found:
        print("User not found ")
        
def delete_contact():
    name=input("Enter name")
    found=False
    for i in range(0,len(contacts)):
        if name in contacts[i]["name"]:
            contacts.pop(i)
            found=True
            break
    if not found:
        print("Name not found")

def exit():
    print("Exit")
    
print("""
1) Add contact (name, phone, email)
2) Display all contacts
3) Search contact by name
4) Update contact information
5) Delete contact
6) Exit""")       
        
while True:
    chooes=int(input("Enter choice : "))
    
    if chooes==1:
        add_contact()
    elif chooes==2:
        view_contact()

    elif chooes==3:
        search_contact_name()
    elif chooes==4:
        update_contact()
    elif chooes==5:
        delete_contact()

    elif chooes==6:
        exit()
        break
    else:
        print("invalid input")