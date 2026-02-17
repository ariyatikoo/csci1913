def is_prime(n):
    if n == 2:
        return True
    i = 2
    while i < ((n**0.5) + 1):
        if (n % i == 0):
            return False
        i += 1
    return True

def get_primes(n):
    i = 2
    prime_tuple = ()
    while i <= n:
        if (is_prime(i)):
            prime_tuple += (i,)
        i += 1
    return prime_tuple

if __name__ == "__main__":
    assert is_prime(2) == True
    assert is_prime(4) == False
    assert is_prime(29) == True
    assert is_prime(53) == True
    assert is_prime(54) == False

    assert get_primes(2) == (2,)
    assert get_primes(4) == (2, 3)
    assert get_primes(29) == (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)
    assert get_primes(53) == (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
    assert get_primes(54) == (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)


    print("Passed all tests")
