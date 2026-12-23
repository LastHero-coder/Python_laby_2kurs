import pytest


def flatten_list(nested_list):
    result = []
    for item in nested_list:
        if isinstance(item, list):
            # Если элемент сам является списком — раскрываем его рекурсивно
            result.extend(flatten_list(item))
        else:
            # Обычный элемент просто добавляем в итоговый список
            result.append(item)
    return result


# --- Тесты pytest ---

# 1. Плоский список (без вложенности)
def test_flat_list():
    assert flatten_list([1, 2, 3]) == [1, 2, 3]


# 2. Список с глубокой вложенностью
def test_deep_nesting():
    assert flatten_list([1, [2, [3, 4], 5], 6]) == [1, 2, 3, 4, 5, 6]
    assert flatten_list([[[1]], [2, [3, [4]]]]) == [1, 2, 3, 4]


# 3. Списки с пустыми подсписками
def test_empty_sublists():
    assert flatten_list([1, [], [2, []], 3]) == [1, 2, 3]
    assert flatten_list([[], [[]], []]) == []


# 4. Пустой исходный список
def test_empty_list():
    assert flatten_list([]) == []


if __name__ == "__main__":
    # Наглядный вывод работы функции
    print("Плоский список:        ", flatten_list([1, 2, 3]))
    print("Глубокая вложенность:  ", flatten_list([1, [2, [3, 4], 5], 6]))
    print("С пустыми подсписками: ", flatten_list([1, [], [2, []], 3]))
    print("Пустой список:         ", flatten_list([]))
    print("-" * 40)

    pytest.main([__file__, "-v"])
    