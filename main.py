"""Лабораторная работа № 6: Алгоритмы сортировки и бинарного поиска (Вариант Б)."""

from __future__ import annotations

from random import Random
from time import perf_counter


def insertion_sort(values: list[int]) -> list[int]:
    """Возвращает новый список, отсортированный по возрастанию методом вставок."""
    result = values[:]
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


def binary_search(
    sorted_values: list[int],
    target: int,
    verbose: bool = False,
) -> int:
    """Итеративный бинарный поиск. Возвращает индекс target или -1."""
    left, right = 0, len(sorted_values) - 1
    while left <= right:
        middle = (left + right) // 2
        value = sorted_values[middle]
        if verbose:
            print(f"left={left}, middle={middle}, right={right}, value={value}")
        if value == target:
            return middle
        if value < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1


def binary_search_trace(a: list[int], target: int) -> int:
    """Бинарный поиск с пошаговой трассировкой границ left, middle, right."""
    return binary_search(a, target, verbose=True)


def linear_search(values: list[int], target: int) -> int:
    """Линейный поиск элемента в списке. Возвращает индекс или -1."""
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1


def lower_bound(a: list[int], target: int) -> int:
    """Возвращает индекс первого элемента, не меньшего target (>= target)."""
    left, right = 0, len(a)
    while left < right:
        middle = (left + right) // 2
        if a[middle] < target:
            left = middle + 1
        else:
            right = middle
    return left


def upper_bound(a: list[int], target: int) -> int:
    """Возвращает индекс первого элемента, строго большего target (> target)."""
    left, right = 0, len(a)
    while left < right:
        middle = (left + right) // 2
        if a[middle] <= target:
            left = middle + 1
        else:
            right = middle
    return left


def check_algorithms() -> None:
    """Контрольные тесты корректности сортировки и поиска."""
    tests = [
        [],
        [7],
        [3, 1, 2],
        [1, 2, 3],
        [3, 2, 1],
        [5, 1, 5, 2, 5],
        [-2, 0, -1, 4],
    ]
    for data in tests:
        snapshot = data[:]
        expected = sorted(data)
        actual = insertion_sort(data)
        assert actual == expected, f"Ошибка сортировки на {data}: {actual} != {expected}"
        assert data == snapshot, "Исходный список был изменён!"

    # Проверка на 20 случайных списках (Упражнение 7)
    rng = Random(19)
    for k in range(20):
        sample = [rng.randint(-500, 500) for _ in range(rng.randint(0, 80))]
        assert insertion_sort(sample) == sorted(sample), f"Ошибка на случайном тесте #{k + 1}"

    data = [-10, -3, 0, 4, 4, 9, 20]
    assert binary_search(data, -10) == 0
    assert binary_search(data, 4) in (3, 4)
    assert binary_search(data, 20) == 6
    assert binary_search(data, 100) == -1
    assert binary_search([], 5) == -1

    # Проверка lower_bound / upper_bound
    assert lower_bound([1, 2, 2, 2, 5], 2) == 1
    assert lower_bound([1, 2, 2, 2, 5], 3) == 4
    assert lower_bound([1, 2, 2, 2, 5], 9) == 5
    assert lower_bound([1, 2, 2, 2, 5, 8], 2) == 1
    assert upper_bound([1, 2, 2, 2, 5, 8], 2) == 4

    print("Все контрольные тесты (включая 20 случайных списков) успешно пройдены!")


def _measure_avg(fn, repeats: int = 3) -> tuple[float, float, float]:
    """Замеряет время выполнения fn() в миллисекундах (среднее, min, max) за repeats запусков."""
    times: list[float] = []
    for _ in range(repeats):
        start = perf_counter()
        fn()
        times.append((perf_counter() - start) * 1000.0)
    return sum(times) / len(times), min(times), max(times)


def benchmark(repeats: int = 3) -> None:
    """Экспериментальная оценка скорости сортировки и поиска (Вариант Б)."""
    rng = Random(42)

    print("\n1. СРАВНЕНИЕ SORT / BINARY SEARCH (среднее из 3 запусков, мс)")
    print("-" * 82)
    print(f"{'N':>7} | {'Тип данных':<15} | {'Insertion, мс':>14} | {'sorted(), мс':>13} | {'Binary 1000, мс':>16}")
    print("-" * 82)

    cases: list[tuple[int, str, list[int]]] = []
    for n in (100, 1000, 5000, 10000):
        cases.append((n, "случайный", [rng.randint(-10**6, 10**6) for _ in range(n)]))
    cases.append((5000, "отсортированный", list(range(5000))))
    cases.append((5000, "обратный", list(range(5000, 0, -1))))

    for n, kind, data in cases:
        ins_avg, ins_min, ins_max = _measure_avg(lambda d=data: insertion_sort(d), repeats)
        srt_avg, _, _ = _measure_avg(lambda d=data: sorted(d), repeats)
        ordered = sorted(data)
        queries = [rng.choice(ordered) for _ in range(1000)]
        bin_avg, _, _ = _measure_avg(
            lambda o=ordered, q=queries: [binary_search(o, t) for t in q],
            repeats,
        )
        print(
            f"{n:>7} | {kind:<15} | {ins_avg:>14.3f} | {srt_avg:>13.3f} | {bin_avg:>16.3f}"
            f"   (min..max ins: {ins_min:.2f}..{ins_max:.2f})"
        )

    print("\n2. СРАВНЕНИЕ ЛИНЕЙНОГО И БИНАРНОГО ПОИСКА (1000 запросов, среднее из 3 запусков, мс)")
    print("-" * 74)
    print(f"{'N':>8} | {'Linear 1000, мс':>16} | {'Binary 1000, мс':>16} | {'Ускорение':>12}")
    print("-" * 74)
    for n in (100, 1000, 10000, 100000):
        ordered = list(range(n))
        queries = [rng.randint(0, n - 1) for _ in range(1000)]
        lin_avg, _, _ = _measure_avg(
            lambda o=ordered, q=queries: [linear_search(o, t) for t in q],
            repeats,
        )
        bin_avg, _, _ = _measure_avg(
            lambda o=ordered, q=queries: [binary_search(o, t) for t in q],
            repeats,
        )
        speedup = lin_avg / bin_avg if bin_avg > 0 else 0.0
        print(f"{n:>8} | {lin_avg:>16.3f} | {bin_avg:>16.3f} | {speedup:>11.1f}x")


if __name__ == "__main__":
    check_algorithms()
    print("\nТрассировка binary_search_trace([3, 8, 12, 17, 21, 25, 30], 21):")
    print("Результат:", binary_search_trace([3, 8, 12, 17, 21, 25, 30], 21))
    print("\nТрассировка binary_search_trace([3, 8, 12, 17, 21, 25, 30], 20):")
    print("Результат:", binary_search_trace([3, 8, 12, 17, 21, 25, 30], 20))
    benchmark(repeats=3)
