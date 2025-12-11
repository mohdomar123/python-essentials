def bubblesort(l):
    n = len(l)
    for i in range(n-1):
        swapped = False
        for j in range(n-i-1):
            if l[j] > l[j+1]:
                l[j],l[j+1]=l[j+1],l[j]
                swapped = True
        if not swapped:
            break

    return l

if __name__ == '__main__':
    l=[5,7,2,1,0]
    print(bubblesort(l))