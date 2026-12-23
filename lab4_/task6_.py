import unittest


def compress_string(text):
    if not text:
        return ""

    compressed = []
    count = 1

    for i in range(1, len(text)):
        if text[i] == text[i - 1]:
            count += 1
        else:
            compressed.append(text[i - 1] + str(count))
            count = 1

    # Добавляем последний символ с его счётчиком
    compressed.append(text[-1] + str(count))
    result = "".join(compressed)

    # Если сжатая строка не короче исходной — возвращаем исходную
    if len(result) < len(text):
        return result
    return text


class TestCompressString(unittest.TestCase):
    # 1. Строки с длинными повторами
    def test_long_repeats(self):
        self.assertEqual(compress_string("aabcccccaaa"), "a2b1c5a3")
        self.assertEqual(compress_string("aaabb"), "a3b2")

    # 2. Строки без повторяющихся символов
    def test_no_repeats(self):
        self.assertEqual(compress_string("abcdef"), "abcdef")
        self.assertEqual(compress_string("aaab"), "aaab")  # "a3b1" не короче "aaab"

    # 3. Строка из одного символа
    def test_single_char(self):
        self.assertEqual(compress_string("a"), "a")

    # 4. Пустая строка
    def test_empty_string(self):
        self.assertEqual(compress_string(""), "")


if __name__ == "__main__":
    # Наглядный вывод работы функции
    print("aabcccccaaa ->", compress_string("aabcccccaaa"))
    print("abcdef      ->", compress_string("abcdef"))
    print("a           ->", compress_string("a"))
    print("пустая      ->", repr(compress_string("")))
    print("-" * 40)

    unittest.main()