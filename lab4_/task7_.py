import pytest


def is_strong_password(password):
    # 1. Длина не менее 8 символов
    if len(password) < 8:
        return False

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False
    special_chars = "!@#$%^&*"

    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif char in special_chars:
            has_special = True

    # Пароль надёжен, только если есть все 4 типа символов
    return has_upper and has_lower and has_digit and has_special


# --- Тесты pytest (проверяем нарушение каждого условия отдельно) ---

# 1. Полностью валидный пароль
def test_valid_password():
    assert is_strong_password("Abcdef1!") is True
    assert is_strong_password("StrongPass9#") is True


# 2. Слишком короткий
def test_too_short():
    assert is_strong_password("Ab1!xyz") is False  # 7 символов


# 3. Нет цифр
def test_no_digit():
    assert is_strong_password("Abcdefg!") is False


# 4. Нет заглавных букв
def test_no_uppercase():
    assert is_strong_password("abcdef1!") is False


# 5. Нет строчных букв
def test_no_lowercase():
    assert is_strong_password("ABCDEF1!") is False


# 6. Нет спецсимвола
def test_no_special():
    assert is_strong_password("Abcdef12") is False


if __name__ == "__main__":
    # Наглядный вывод работы функции
    print("Abcdef1!   ->", is_strong_password("Abcdef1!"))    # True
    print("Ab1!xyz    ->", is_strong_password("Ab1!xyz"))     # False (короткий)
    print("Abcdefg!   ->", is_strong_password("Abcdefg!"))    # False (нет цифры)
    print("abcdef1!   ->", is_strong_password("abcdef1!"))    # False (нет заглавной)
    print("ABCDEF1!   ->", is_strong_password("ABCDEF1!"))    # False (нет строчной)
    print("Abcdef12   ->", is_strong_password("Abcdef12"))    # False (нет спецсимвола)
    print("-" * 40)

    pytest.main([__file__, "-v"])