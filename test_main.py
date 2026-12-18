import unittest
from main import partition, statistic

class StatisticTests(unittest.TestCase):

    # На [2, 2, 2] опорный остаётся на индексе 2.
    def test_equal(self):
        values = [2, 2, 2]
        self.assertEqual(partition(values, 0, 2), 2)

    # В [3, 1, 4, 2] второй минимум 2 найден на первом шаге.
    def test_found(self):
        values = [3, 1, 4, 2]
        first, history = statistic(values, 2, True)
        self.assertEqual(history, [1])
        self.assertEqual(first[1], 2)

    # Для 4 в [3, 1, 4, 2] ожидаем индексы 1, 2, 3 и ответ 4.
    def test_history(self):
        values = [3, 1, 4, 2]
        first, history = statistic(values, 4, True)
        self.assertEqual(first, [1, 2, 4, 3])
        self.assertEqual(history, [1, 2, 3])
        self.assertEqual(values[3], 4)