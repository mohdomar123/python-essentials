def printnumbers(n,i):


    while i < n:
        print(i, end=' ')
        i += 1


    return i

# Output: 1 2 3 4 5 6 7 8 9 10

if __name__ == '__main__':
    n=10
    i=1
    print(printnumbers(n,i))