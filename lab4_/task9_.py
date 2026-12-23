import string
import pytest


def word_frequency(text):
    if not text or not text.strip():
        return {}

    words = text.lower().split()
    result = {}

    for word in words:
        # Убираем знаки препинания только по краям слова
        clean_word = word.strip(string.punctuation)
        if clean_word:
            result[clean_word] = result.get(clean_word, 0) + 1

    return result


# --- Фикстура с примером текста (как требуется в задании) ---
@pytest.fixture
def sample_text():
    return "Cat, cat! Dog. CAT? Hello, world... hello!"


# --- Тесты pytest ---

# 1. Учет регистра ("Cat" и "cat" как одно слово) и знаков препинания
def test_word_frequency_with_fixture(sample_text):
    assert word_frequency(sample_text) == {
        "cat": 3,
        "dog": 1,
        "hello": 2,
        "world": 1,
    }


# 2. Обработка пустой строки
def test_empty_string():
    assert word_frequency("") == {}
    assert word_frequency("   ") == {}


# 3. Строка только из знаков препинания и пробелов
def test_only_punctuation():
    assert word_frequency("!!! ,,, ... ???") == {}


# 4. Простой текст без пунктуации и смешанным регистром
def test_mixed_case_simple():
    assert word_frequency("Apple apple APPLE banana") == {
        "apple": 3,
        "banana": 1,
    }


if __name__ == "__main__":
    # Наглядный вывод работы функции
    demo = "Cat, cat! Dog. CAT? Hello, world... hello!"
    print("Текст:", demo)
    print("Частоты:", word_frequency(demo))
    print("Пустая строка:", word_frequency(""))
    print("Только знаки препинания:", word_frequency("!!! ,,, ... ???"))
    print("-" * 40)

    pytest.main([__file__, "-v"])