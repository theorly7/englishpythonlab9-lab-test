# utils.py

def is_prime(n):
    if not isinstance(n, int) or n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def factorial(n):
    if not isinstance(n, int) or n < 0:
        raise ValueError("Factorial is defined only for non-negative integers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def gcd(a, b):
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Arguments must be integers")
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a