def secondlargest(l):
    max1= -1
    max2= -1

    for n in l:
        if n > max1:
            max2=max1
            max1=n
        elif n > max2 and n!=max1:
            max2=n

    return max2

if __name__ == '__main__':
    l=[10,20,45,12]
    print(secondlargest(l))





