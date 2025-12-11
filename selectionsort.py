def selsort(l):
    n=len(l)
    for i in range(n-1):
        min_indx =i
        for j in range(i+1,n):
            if l[j] < l[min_indx]:
                min_indx = j
        l[min_indx],l[i] = l[i],l[min_indx]

    return l

if __name__ == '__main__':
    l=[10,11,9,8,5]
    print(selsort(l))
