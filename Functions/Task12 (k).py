def is_prime(number) :
    if number <= 1 :
        return False
    for i in range(2, int(number ** 0.5) + 1 ) :
        if number % i == 0 :
            return False
        return True

# Demonstration
test_numbers = [1, 2, 4, 17, 20, 29]
for num in test_numbers :
 print(f"Is {num} prime ? {is_prime(num)} ")

    