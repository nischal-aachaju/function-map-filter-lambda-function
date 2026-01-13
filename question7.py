
"""7. Create a function, remove_at_idx, with the following features:
 Takes a list as its first argument.
 Takes a positive index as its second argument.
 Removes the element at the given index and decreases the index of all
subsequent elements by one.
 Returns a new list
    """
    

    
lst=["Nischal","Nirjal","samir","Anurag","Norman","1","2","3","4","5","6","7","8","9"]  
index= 1
def remove_at_idx (lst,index):
    new_lst=lst.copy()
    new_lst.pop(index)
    return new_lst
print(remove_at_idx(lst,index))

