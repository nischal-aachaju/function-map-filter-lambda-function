'''
6. Create a function, skip_two that takes a list as input, and returns a list that: Starts
with the second element of the input. While skipping every two elements. Does
not keep any element whose index is greater than 11
'''

lst=["Nischal","Nirjal","samir","Anurag","Norman","1","2","3","4","5","6","7","8","9"]

# def skip_two (lst):
#     relst=[]
#     for i in range(1,len(lst),3):
#         if i>11:
#             break
#         relst.append(lst[i])
#     return relst       
# print(skip_two(lst))


def skip_two(lst):
    new_list=[]
    for i in range(1,11):
        new_list.append(lst[i])
    return new_list
print(skip_two(lst))