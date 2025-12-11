def removeduplicates(mylist):

    unique_list=''
    for i in mylist:
        if i not in unique_list:
            unique_list+=i


    return unique_list

mylist='aabbccddd'
print(removeduplicates(mylist))
