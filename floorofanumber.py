def findFloor(arr , x):
    n = len(arr)
    low = 0
    high = n - 1
    floor = -1
    while low <= high:
        mid = (low + high) // 2

        if arr[mid] <= x:
            floor = mid
            low = mid + 1
        else:
            high = mid - 1

    return floor

if __name__ == '__main__':
    arr=[10,20,30,30,40,50,60]
    x=20
    print(findFloor(arr, x))