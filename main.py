# Для --values используйте type=int, nargs="+".
# Флаг --finish задаётся через action="store_true".
# Ранг начинается с 1, индекс элемента в списке — с 0.

import argparse
import sys


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()


def build_parser():
    """Создаёт и возвращает парсер командной строки."""
    parser = argparse.ArgumentParser(
        prog="mathtool-exam",
        description="Поиск порядковой статистики массива",
        allow_abbrev=False,
    )

    parser.add_argument(
        "--values",
        type=int,
        nargs="+",
        required=True,
        help="элементы массива",
    )
    parser.add_argument(
        "--rank",
        type=int,
        required=True,
        help="номер порядковой статистики, начиная с 1",
    )
    parser.add_argument(
        "--finish",
        action="store_true",
        help="продолжить поиск до конца",
    )

    return parser


def partition(values, left, right):
    """Разбивает часть массива по Ломуто и возвращает индекс опорного."""
    pivot = values[right]
    i = left

    for j in range(left, right):
        if values[j] <= pivot:
            values[i], values[j] = values[j], values[i]
            i += 1

    values[i], values[right] = values[right], values[i]
    return i


def statistic(values, k, finish=False):
    """Возвращает массив после первого шага и историю индексов."""
    size = len(values)

    if not 1 <= k <= size:
        raise ValueError(f"ОШИБКА: номер должен быть от 1 до {size}")

    target = k - 1
    left = 0
    right = size - 1

    index = partition(values, left, right)
    first = values.copy()
    history = [index]

    while finish and index != target:
        if target < index:
            right = index - 1
        else:
            left = index + 1

        index = partition(values, left, right)
        history.append(index)

    return first, history


def handle_select(args):
    """Обрабатывает поиск порядковой статистики."""
    values = args.values
    first, history = statistic(values, args.rank, args.finish)

    index = history[0]
    target = args.rank - 1

    print_list(first)
    print(index)

    if target == index:
        print("FOUND", first[index])
    elif target < index:
        print(0, index - 1)
    else:
        print(index + 1, len(values) - 1)

    if args.finish:
        print_list(history)
        print(values[target])

    return 0


def main(args=None):
    """Запускает приложение."""
    parser = build_parser()
    args = parser.parse_args(args)

    try:
        return handle_select(args)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))