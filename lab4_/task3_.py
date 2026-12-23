import unittest


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


class TestIsPrime(unittest.TestCase):
    # 1. Граничные случаи: отрицательные числа, 0, 1
    def test_negative_and_small(self):
        self.assertFalse(is_prime(-7))
        self.assertFalse(is_prime(-1))
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))

    # 2. Составные числа
    def test_composite_numbers(self):
        self.assertFalse(is_prime(4))
        self.assertFalse(is_prime(10))
        self.assertFalse(is_prime(100))

    # 3. Простые числа (включая большие)
    def test_prime_numbers(self):
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(3))
        self.assertTrue(is_prime(17))
        self.assertTrue(is_prime(7919))      # большое простое число


if __name__ == "__main__":
    # Наглядный вывод работы функции
    print("-5 ->", is_prime(-5))
    print("0  ->", is_prime(0))
    print("1  ->", is_prime(1))
    print("4  ->", is_prime(4))
    print("10 ->", is_prime(10))
    print("2  ->", is_prime(2))
    print("17 ->", is_prime(17))
    print("7919 ->", is_prime(7919))
    print("-" * 40)

    unittest.main()