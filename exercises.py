"""Выполнение 7 обязательных упражнений (Раздел 10 ЛР № 6)."""

from __future__ import annotations

from random import Random

from main import binary_search, binary_search_trace, insertion_sort, lower_bound, upper_bound


def run_exercises() -> None:
    print("=" * 72)
    print("УПРАЖНЕНИЕ 1. Трассировка сортировки вставками для [7, 4, 6, 2, 5]")
    print("=" * 72)
    arr = [7, 4, 6, 2, 5]
    print(f"Исходный список: {arr}")
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
        print(f"i = {i} (key = {key}): префикс 0..{i} = {arr[:i + 1]} | весь список = {arr}")

    print("\n" + "=" * 72)
    print("УПРАЖНЕНИЕ 3. Трассировка бинарного поиска на [2, 5, 8, 11, 15, 19, 23, 31]")
    print("=" * 72)
    sample = [2, 5, 8, 11, 15, 19, 23, 31]
    print("Поиск target = 19:")
    idx19 = binary_search_trace(sample, 19)
    print(f"Итог для 19: индекс = {idx19}")
    print("\nПоиск target = 20:")
    idx20 = binary_search_trace(sample, 20)
    print(f"Итог для 20: индекс = {idx20} (не найден)")

    print("\n" + "=" * 72)
    print("УПРАЖНЕНИЕ 4. Неотсортированный вход для binary_search")
    print("=" * 72)
    unsorted = [50, 10, 40, 20, 30]
    target = 10
    res = binary_search_trace(unsorted, target)
    print(f"Список {unsorted}, ищем существующий элемент {target} -> результат: {res} (ОШИБКА!)")

    print("\n" + "=" * 72)
    print("УПРАЖНЕНИЕ 5. lower_bound и upper_bound для повторов")
    print("=" * 72)
    dup = [1, 2, 2, 2, 5, 8]
    lb = lower_bound(dup, 2)
    ub = upper_bound(dup, 2)
    print(f"Массив: {dup}, target = 2")
    print(f"lower_bound = {lb} (первое вхождение), upper_bound = {ub} (за последним), кол-во вхождений = {ub - lb}")
    print(f"Доп. проверки [1, 2, 2, 2, 5]: lb(2)={lower_bound([1, 2, 2, 2, 5], 2)}, lb(3)={lower_bound([1, 2, 2, 2, 5], 3)}, lb(9)={lower_bound([1, 2, 2, 2, 5], 9)}")

    print("\n" + "=" * 72)
    print("УПРАЖНЕНИЕ 7. Контрольная проверка insertion_sort == sorted() на 20 случайных списках")
    print("=" * 72)
    rng = Random(42)
    for idx in range(1, 21):
        data = [rng.randint(-1000, 1000) for _ in range(rng.randint(0, 100))]
        assert insertion_sort(data) == sorted(data)
    print("Все 20 случайных проверок assert insertion_sort(data) == sorted(data) пройдены успешно!")


if __name__ == "__main__":
    run_exercises()
