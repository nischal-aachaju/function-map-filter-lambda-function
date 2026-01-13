'''9. Write a Python program that implements a simple user registration and login
system with the following requirements:
Create a global dictionary called users_db to store user information. Implement a
register_user(username, password, email) function that:
 Checks if the username already exists and returns ‘Username
already exists’ if it does
 Stores the user's password and email in the database
 Returns a success message in the format: Registration successful for
{username}
Implement a login_user(username, password) function that:
 Returns ‘User not found’ if the username doesn't exist
 Returns ‘Incorrect password’ if the password is wrong
 Returns ‘Welcome back, {username}’ if login is successful
 Test the program by registering three users:
 ram with password ‘ram123’ and email ‘ram@email.com’
 shyam with password ‘shyam456’ and email ‘shyam@email.com’
 hari with password ‘hari231’ and email ‘hari@email.com’'''


# user_db ={}


# def register_user(username,password,email):
#     if username in user_db:
#         return "Username already exists"
    
#     user_db[username] = {
#         "password":password,
#         "email":email,
#     }
    
#     return f"User registration successful for {username}"

# def login_user(username,password):
#     if username not in user_db:
#         return "User not found"
    
#     elif user_db[username]["password"] != password:
#         return "invalid password"
#     else:
#         return f"welcome back,{username}"
    
# print(register_user("ram","ram123","ram@email.com"))

# print(user_db)
# print(login_user("ram","ram123"))


#-------------take 2 (improved )------------



user_db={}
def register_user(username,password,email):
   
    if username in user_db:
        return "User already exists"
    user_db[username]={
        "password":password,
        "email":email
    }
    return f"Registration successful for {username.upper()}"

def login_user (username,password):
    
    if username not in user_db:
        return "User not found"
    else:
        if user_db[username]["password"]!= password:
            return "Incorrect password"
        else:
            return f"Welcome back, '{username.upper()}'"
        
while True:
    print(".....Register.....")
    username=input("username :")
    password= input("password :")
    email=input("email : ")
    print(register_user(username,password,email))
    login=input("login (y/n)")
    if login=="y":
        print(".....Login.....")
        username=input("username :")
        password= input("password :")
        print(login_user(username,password))
        logout=input("Log out (y/n)")
        
        if logout=="y":
            break
        
        else :
            pass
    