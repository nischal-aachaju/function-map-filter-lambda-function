'''
8. You are developing a data-cleaning tool for a messaging application. The
application collects user input which may contain special characters like @, #, !,
%, etc., which could be problematic during processing or searching. To sanitize
this input, your task is to replace all special characters with a # symbol, while
keeping letters and digits unchanged. Write a Python program that:
 Accepts a string input from the user.
 Replaces all non-alphanumeric characters (special characters) with #.
 Prints the cleaned string.
'''

user_input=input("Enter  message.")

cleaner= str.maketrans("!@$%^&","######")

user_clean_data=user_input.translate(cleaner)

print(user_clean_data)