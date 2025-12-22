def binarysearch(l,x):
    low=0
    high=len(l)-1
    while low <= high:
        mid=(low+high)//2
        if l[mid] == x:
            return mid
        elif l[mid] < x:
            low =mid+1
        else:
            high =mid-1

    return -1

if __name__ == '__main__':
    l=[1,7,8,9,10,11]
    x=10
    result=binarysearch(l,x)

    if result!=-1:
        print(f"The number you are searching for is found at index {result}")

    else:
        print(f"Oops the number is not present in the list")


