def reverse_string(l):

    rev=""
    for i in l:
        rev = i+rev


    return  rev

if __name__ == '__main__':
    l="aabccdd"
    print(reverse_string(l))
