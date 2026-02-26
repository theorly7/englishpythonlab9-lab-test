# test_utils.py

import pytest
from utils import is_prime, factorial, gcd


@pytest.fixture
def sample_numbers():
    return {
        'primes': [2, 3, 5, 7, 11, 13],
        'non_primes': [1, 4, 6, 8, 9, 10],
        'factorial_cases': [(0, 1), (1, 1), (5, 120), (7, 5040)],
        'gcd_cases': [(12, 18, 6), (100, 50, 50), (17, 19, 1), (0, 5, 5)]
    }


# is_prime tests
@pytest.mark.parametrize("number, expected", [
    (2, True), (3, True), (4, False), (17, True),
    (20, False), (1, False), (0, False), (-5, False)
])
def test_is_prime_parametrized(number, expected):
    assert is_prime(number) == expected


def test_is_prime_non_integer():
    assert is_prime(3.14) is False
    assert is_prime("5") is False


# factorial tests
@pytest.mark.parametrize("n, expected", [
    (0, 1), (1, 1), (3, 6), (5, 120), (10, 3628800)
])
def test_factorial_parametrized(n, expected):
    assert factorial(n) == expected


def test_factorial_negative():
    with pytest.raises(ValueError):
        factorial(-1)


def test_factorial_non_integer():
    with pytest.raises(ValueError):
        factorial(2.5)


# gcd tests
@pytest.mark.parametrize("a, b, expected", [
    (12, 18, 6),
    (100, 50, 50),
    (17, 19, 1),
    (0, 5, 5),
    (-12, 18, 6),
    (48, 18, 6)
])
def test_gcd_parametrized(a, b, expected):
    assert gcd(a, b) == expected


def test_gcd_type_error():
    with pytest.raises(TypeError):
        gcd(12.5, 10)
    with pytest.raises(TypeError):
        gcd("12", 10)


# Using fixture tests
def test_is_prime_with_fixture(sample_numbers):
    for num in sample_numbers['primes']:
        assert is_prime(num) is True
    for num in sample_numbers['non_primes']:
        assert is_prime(num) is False


def test_factorial_with_fixture(sample_numbers):
    for n, expected in sample_numbers['factorial_cases']:
        assert factorial(n) == expected


def test_gcd_with_fixture(sample_numbers):
    for a, b, expected in sample_numbers['gcd_cases']:
        assert gcd(a, b) == expected