""""1. You have a list containing mixed data types represented as strings. Write a Python
program using a filter() and lambda function to keep only the alphabetic items
(letters only) and remove any numeric strings from the list."
items = ['sql', '123', 'python']
"""

items = ['sql', '123', 'python']

Newitems= list(filter(lambda x:x.isalpha(),items))
print(Newitems)