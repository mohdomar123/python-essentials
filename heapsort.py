def buildHeap(arr):
    n=len(arr)
    for i in range((n-2)//2,-1,-1):
        maxHeapify(arr,n,i)

def maxHeapify(arr,n,i):
    largest =i
    left =2*i+1
    right =2*i+2

    if left < n and arr[left] > arr[largest]:
        largest = left

    if right < n and arr[right] > arr[largest]:
        largest = right

    if i!=largest:
        arr[i],arr[largest] = arr[largest],arr[i]
        maxHeapify(arr,i,largest)

def heapsort(arr):
    n=len(arr)
    buildHeap(arr)
    for i in range(n-1,0,-1):
        arr[i],arr[0] =arr[0],arr[i]
        maxHeapify(arr,i,0)

    return arr

if __name__ == '__main__':
    arr =[10,8,4,7,2]
    print(heapsort(arr))