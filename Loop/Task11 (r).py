def is_prime(num) :
    if num <=1 :
        return False
    for i in range(2, int(num**0.5) + 1) :
        if num % i == 0 :
            return False
        return True

    # Find and print all prime numbers between 1 and 100
    primes = [num for num in range(1, 101) if is_prime(num)]
    print(f"Prime numbers between 1 and 100 are : {primes}")
    print(f"Total prime numbers between 1 and 100 are : {len(primes)}")