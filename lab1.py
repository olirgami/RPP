import random

def fetch_user_data():
    """
    Запрашивает у пользователя ввод чисел для формирования списка.
    :return: Заполненный список целых чисел.
    """
    while True:
        try:
            numbers = list(map(int, input("Введите числа, разделяя их пробелом: ").split()))
            return numbers
        except ValueError:
            print("Ошибка ввода данных. Попробуйте ещё раз.")

def generate_random_data():
    """
    Создает список со случайными значениями в указанном пользователем диапазоне.
    :return: Список, наполненный случайными числами.
    """
    count = int(input("Укажите количество элементов в списке: "))
    min_val = int(input("Укажите минимальный элемент: "))
    max_val = int(input("Укажите максимальный элемент: "))
    random_list = [random.randint(min_val, max_val) for _ in range(count)]
    return random_list

def sort_by_builtin(data):
    """
    Сортировка списка с применением стандартного функционала Python.
    :param data: Список для обработки.
    :return: Результат встроенной сортировки.
    """
    if not data:
        return data
    data.sort()
    return data

def perform_quick_sort(array, start_idx, end_idx):
    """
    Реализация алгоритма быстрой сортировки вручную.
    :param array: Обрабатываемый массив данных.
    :param start_idx: Левая граница текущего участка.
    :param end_idx: Правая граница текущего участка.
    """
    if start_idx < end_idx:
        pivot_point = array[(start_idx + end_idx) // 2]
        left_ptr = start_idx
        right_ptr = end_idx

        while left_ptr <= right_ptr:
            while array[left_ptr] < pivot_point:
                left_ptr += 1
            while array[right_ptr] > pivot_point:
                right_ptr -= 1
            if left_ptr <= right_ptr:
                array[left_ptr], array[right_ptr] = array[right_ptr], array[left_ptr]
                left_ptr += 1
                right_ptr -= 1

        perform_quick_sort(array, start_idx, right_ptr)
        perform_quick_sort(array, left_ptr, end_idx)

def sort_manually(data):
    """
    Организует процесс ручной быстрой сортировки без встроенных методов.
    :param data: Исходный набор данных.
    :return: Полностью отсортированный список.
    """
    if not data:
        return data
    perform_quick_sort(data, 0, len(data) - 1)
    return data


while True:
    try:
        input_type = int(
            input(
                "Как подготовить список? 1 - Ручной ввод, 2 - Случайная генерация: "
            )
        )
        if input_type in [1, 2]:
            break
        print("Некорректный выбор. Введите 1 или 2.")
    except ValueError:
        print("Требуется ввести число.")

if input_type == 1:
    values = fetch_user_data()
elif input_type == 2:
    values = generate_random_data()
    print("Созданный список:", *values)

while True:
    try:
        method_type = int(
            input(
                "Способ сортировки: 1 - Встроенный (стандартный), 2 - Ручной: "
            )
        )
        if method_type in [1, 2]:
            break
        print("Некорректный выбор. Введите 1 или 2.")
    except ValueError:
        print("Требуется ввести число.")

if method_type == 1:
    sort_by_builtin(values)
elif method_type == 2:
    sort_manually(values)

if not values:
    print("Массив пуст.")
else:
    print("Результат сортировки:", *values)