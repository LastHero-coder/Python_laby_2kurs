import unittest


def count_vowels(text):
    vowels = "аеёиоуыэюяaeiou"
    count = 0
    for char in text.lower():
        if char in vowels:
            count += 1
    return count


class TestCountVowels(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(count_vowels(""), 0)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("bcdfg"), 0)

    def test_mixed_case(self):
        self.assertEqual(count_vowels("Привет Мир"), 3)
        self.assertEqual(count_vowels("Hello World"), 3)

    def test_digits_and_punctuation(self):
        self.assertEqual(count_vowels("Hello, World! 123"), 3)


if __name__ == "__main__":
    print('"" ->', count_vowels(""))
    print('"bcdfg" ->', count_vowels("bcdfg"))
    print('"Привет Мир" ->', count_vowels("Привет Мир"))
    print('"Hello, World! 123" ->', count_vowels("Hello, World! 123"))
    print("-" * 30)
    unittest.main()