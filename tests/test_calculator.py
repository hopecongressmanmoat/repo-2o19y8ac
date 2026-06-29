"""Comprehensive tests for the calculator module."""

import math

import pytest

from src.mathlib.calculator import (
    add,
    divide,
    factorial,
    gcd,
    is_prime,
    lcm,
    multiply,
    power,
    sqrt,
    subtract,
)


class TestAdd:
    def test_positive_numbers(self):
        assert add(2, 3) == 5

    def test_negative_numbers(self):
        assert add(-1, -2) == -3

    def test_mixed_sign(self):
        assert add(-1, 5) == 4

    def test_zeros(self):
        assert add(0, 0) == 0

    def test_floats(self):
        assert add(1.5, 2.5) == 4.0


class TestSubtract:
    def test_positive_result(self):
        assert subtract(10, 4) == 6

    def test_negative_result(self):
        assert subtract(3, 7) == -4

    def test_zeros(self):
        assert subtract(0, 0) == 0


class TestMultiply:
    def test_positive_numbers(self):
        assert multiply(3, 7) == 21

    def test_by_zero(self):
        assert multiply(5, 0) == 0

    def test_negative_numbers(self):
        assert multiply(-3, -4) == 12

    def test_mixed_sign(self):
        assert multiply(-2, 5) == -10


class TestDivide:
    def test_exact_division(self):
        assert divide(10, 2) == 5.0

    def test_fractional_result(self):
        assert divide(7, 2) == 3.5

    def test_negative_divisor(self):
        assert divide(10, -2) == -5.0

    def test_division_by_zero(self):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(10, 0)


class TestPower:
    def test_positive_exponent(self):
        assert power(2, 3) == 8

    def test_zero_exponent(self):
        assert power(5, 0) == 1

    def test_negative_exponent(self):
        assert power(2, -1) == 0.5


class TestSqrt:
    def test_perfect_square(self):
        assert sqrt(9) == 3.0

    def test_zero(self):
        assert sqrt(0) == 0.0

    def test_non_perfect_square(self):
        assert abs(sqrt(2) - math.sqrt(2)) < 1e-10

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            sqrt(-1)


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_positive(self):
        assert factorial(5) == 120

    def test_one(self):
        assert factorial(1) == 1

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative integers"):
            factorial(-1)

    def test_float_raises(self):
        with pytest.raises(ValueError, match="non-negative integers"):
            factorial(3.5)


class TestGcd:
    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_common_factor(self):
        assert gcd(12, 8) == 4

    def test_with_zero(self):
        assert gcd(0, 5) == 5

    def test_negative_inputs(self):
        assert gcd(-12, 8) == 4


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_with_zero(self):
        assert lcm(0, 5) == 0

    def test_same_number(self):
        assert lcm(7, 7) == 7


class TestIsPrime:
    def test_small_primes(self):
        assert is_prime(2) is True
        assert is_prime(3) is True
        assert is_prime(5) is True

    def test_not_prime(self):
        assert is_prime(1) is False
        assert is_prime(0) is False
        assert is_prime(4) is False

    def test_larger_prime(self):
        assert is_prime(97) is True

    def test_larger_composite(self):
        assert is_prime(100) is False

    def test_negative(self):
        assert is_prime(-7) is False

    def test_divisible_by_3(self):
        assert is_prime(9) is False

    def test_prime_past_sqrt_loop(self):
        assert is_prime(29) is True

    def test_composite_divisible_by_i_plus_2(self):
        # 35 = 5 * 7, caught by n % (i+2) == 0 when i=5
        assert is_prime(35) is False
