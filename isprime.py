def isprime(n):

    if n < 2:
        return False

    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False

    return True

def first_n_primes(n):
    primes=[]
    num=2

    while len(primes) < n:
        if isprime(num):
            primes.append(num)
        num+=1

    return primes

if __name__ == '__main__':
    n=50 # run for first 50 prime numbers
    primes=first_n_primes(n)
    print(primes)