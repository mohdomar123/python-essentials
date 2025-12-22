def first_occurence(arr, n, x):
    low = 0
    high = n - 1
    while low <= high:
        mid = (low + high) // 2
        if x > arr[mid]:
            low = mid + 1
        elif x < arr[mid]:
            high = mid - 1

        else:
            if mid == 0 or arr[mid - 1] != arr[mid]:
                return mid
            else:
                high = mid - 1

    return -1


if __name__ == '__main__':
    arr = [1, 2, 3, 4, 5, 5, 6, 7]
    n = len(arr)
    print(first_occurence(arr, n, 1))
