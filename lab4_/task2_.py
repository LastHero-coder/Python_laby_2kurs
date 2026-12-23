import unittest


def find_common_elements(list1, list2):
    result = []
    for item in list1:
        if item in list2 and item not in result:
            result.append(item)
    return result


class TestFindCommonElements(unittest.TestCase):
    # 1. Списки с общими элементами
    def test_common_elements(self):
        self.assertEqual(find_common_elements([1, 2, 3], [2, 3, 4]), [2, 3])

    # 2. Полностью разные списки
    def test_different_lists(self):
        self.assertEqual(find_common_elements([1, 2], [3, 4]), [])

    # 3. Пустые списки
    def test_empty_lists(self):
        self.assertEqual(find_common_elements([], [1, 2]), [])
        self.assertEqual(find_common_elements([1, 2], []), [])
        self.assertEqual(find_common_elements([], []), [])

    # 4. Списки с повторяющимися значениями (без дубликатов в ответе, порядок сохраняется)
    def test_duplicates(self):
        self.assertEqual(find_common_elements([1, 2, 2, 3, 3], [3, 2, 2, 4]), [2, 3])


if __name__ == "__main__":
    # Наглядный вывод работы функции
    print("Общие элементы [1, 2, 3] и [2, 3, 4]:", find_common_elements([1, 2, 3], [2, 3, 4]))
    print("Разные списки [1, 2] и [3, 4]:", find_common_elements([1, 2], [3, 4]))
    print("С пустым списком:", find_common_elements([], [1, 2]))
    print("С дубликатами [1, 2, 2, 3, 3] и [3, 2, 2, 4]:", find_common_elements([1, 2, 2, 3, 3], [3, 2, 2, 4]))
    print("-" * 40)

    unittest.main()