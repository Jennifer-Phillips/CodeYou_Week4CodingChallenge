def is_prime(num):
    # Numbers less than 2 are not prime
    if num < 2:
        return False

    # Check divisibility
    for i in range(2, num):
        if num % i == 0:
            return False

    return True

#Test the function
print(is_prime(1))  # Should return False
print(is_prime(2))  # Should return True
print(is_prime(3))  # Should return True
print(is_prime(4))  # Should return False