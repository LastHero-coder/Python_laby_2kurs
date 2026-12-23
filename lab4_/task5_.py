import pytest


def group_by_length(words):
    result = {}
    for word in words:
        length = len(word)
        if length not in result:
            result[length] = []
        result[length].append(word)
    return result


# --- Тесты pytest ---

# 1. Слова разной длины
def test_different_lengths():
    words = ["a", "bb", "cc", "ddd"]
    assert group_by_length(words) == {
        1: ["a"],
        2: ["bb", "cc"],
        3: ["ddd"],
    }


# 2. Слова одинаковой длины (порядок сохраняется)
def test_same_length():
    assert group_by_length(["aa", "bb", "cc"]) == {
        2: ["aa", "bb", "cc"]
    }


# 3. Пустой список
def test_empty_list():
    assert group_by_length([]) == {}


# 4. Список с пустыми строками
def test_empty_strings_in_list():
    assert group_by_length(["", "a", "", "bb"]) == {
        0: ["", ""],
        1: ["a"],
        2: ["bb"],
    }


if __name__ == "__main__":
    # Наглядный вывод работы функции
    print("Разная длина:", group_by_length(["a", "bb", "cc", "ddd"]))
    print("Одинаковая длина:", group_by_length(["aa", "bb", "cc"]))
    print("Пустой список:", group_by_length([]))
    print("С пустыми строками:", group_by_length(["", "a", "", "bb"]))
    print("-" * 40)

    pytest.main([__file__, "-v"])