def binarysearch(l,x):
    low = 0
    high=len(l)-1
    n=len(l)

    while low <= high:
        mid= (low+high)//2

        if l[mid] == x:
            return mid
        elif l[mid] < x:
            low = mid+1
        else:
            high = mid-1
    return -1

def first_occurence(n,l):
    n=len(l)

    for i in range(n):
        if (l[i] == x):
            return i
    return -1


if __name__ == '__main__':

    l=[1,4,5,5,7,8,9]
    x=5
    n= 7
    print(binarysearch(l,x))
    print(first_occurence(n,l))