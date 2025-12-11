def count_up_to(n):
    i = 1
    while i <= n:
        yield i   # pauses and returns i
        i += 1

if __name__ == '__main__':

# Using the generator
    for num in count_up_to(5):
        print(num)
