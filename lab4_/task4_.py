import string
import pytest


def is_pangram(text):
    # Множество всех букв английского алфавита
    alphabet = set(string.ascii_lowercase)
    # Приводим строку к нижнему регистру и проверяем, что все буквы алфавита есть в тексте
    return alphabet.issubset(set(text.lower()))


# --- Тесты pytest ---

# 1. Классическая панграмма
def test_classic_pangram():
    assert is_pangram("The quick brown fox jumps over the lazy dog") is True
    assert is_pangram("Pack my box with five dozen liquor jugs") is True


# 2. Строки без одной-двух букв
def test_missing_letters():
    assert is_pangram("The quick brown fox jumps over the lazy do") is False
    assert is_pangram("Pack my box with five dozen liquor jug") is False


# 3. Пустая строка
def test_empty_string():
    assert is_pangram("") is False


# 4. Строки со спецсимволами и цифрами
def test_special_chars_and_digits():
    assert is_pangram("!!!123...???") is False
    # Панграмма со спецсимволами и цифрами
    assert is_pangram("The quick brown fox 123 jumps over the lazy dog!!!") is True


if __name__ == "__main__":
    # Наглядный вывод работы функции
    print("Классическая:", is_pangram("The quick brown fox jumps over the lazy dog"))
    print("Не хватает букв:", is_pangram("The quick brown fox jumps over the lazy do"))
    print("Пустая строка:", is_pangram(""))
    print("Только спецсимволы:", is_pangram("!!!123...???"))
    print("-" * 40)

    # Запуск тестов pytest при запуске файла через кнопку ▶
    pytest.main([__file__, "-v"])