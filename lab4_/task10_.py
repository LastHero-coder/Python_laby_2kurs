import pytest


def divide_elements(numbers, divisor):
    # Если делитель равен нулю — выбрасываем ValueError с понятным сообщением
    if divisor == 0:
        raise ValueError("Делитель не может быть равен нулю")

    return [num / divisor for num in numbers]


# --- Тесты pytest ---

# 1. Корректное деление положительных чисел
def test_positive_numbers():
    assert divide_elements([10, 20, 30], 2) == [5.0, 10.0, 15.0]


# 2. Отрицательные числа
def test_negative_numbers():
    assert divide_elements([-10, 20, -30], 2) == [-5.0, 10.0, -15.0]


# 3. Дробные числа
def test_fractional_numbers():
    assert divide_elements([1.5, 3.0, 4.5], 1.5) == [1.0, 2.0, 3.0]


# 4. Деление на ноль — должно выбросить ValueError
def test_division_by_zero():
    with pytest.raises(ValueError):
        divide_elements([10, 20], 0)


# 5. Пустой список (деление на ненулевой делитель)
def test_empty_list():
    assert divide_elements([], 5) == []


if __name__ == "__main__":
    # Наглядный вывод работы функции
    print("Положительные [10, 20, 30] / 2 ->", divide_elements([10, 20, 30], 2))
    print("Отрицательные [-10, 20] / 2    ->", divide_elements([-10, 20], 2))
    print("Дробные [1.5, 3.0] / 1.5       ->", divide_elements([1.5, 3.0], 1.5))
    print("Пустой список [] / 5           ->", divide_elements([], 5))

    # Проверка выброса исключения при делении на 0
    try:
        divide_elements([10, 20], 0)
    except ValueError as e:
        print("Деление на 0 -> ValueError:", e)

    print("-" * 40)

    pytest.main([__file__, "-v"])