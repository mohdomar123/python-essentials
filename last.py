def last_occurence(arr,n,x):
    low=0
    high=n - 1

    while low <=high :
        mid =(low+high)//2
        if arr[mid] > x:
            high =mid-1
        elif arr[mid] < x:
            low=mid+1

        else:

            if mid == n-1 or arr[mid]!=arr[mid+1]:
                return mid

            else:
                low=mid+1

    return -1

if __name__ == '__main__':
    arr=[1,2,3,4,4,5,6,9,9,9,9]
    n=len(arr)
    print(last_occurence(arr,n,9))