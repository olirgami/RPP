import numpy as np


def create_binary_array():
    """
    Запрашивает размеры и формирует случайную матрицу из нулей и единиц.
    """
    while True:
        try:
            rows_count = int(input("Введите число строк (N): "))
            cols_count = int(input("Введите число столбцов (M): "))
            if rows_count > 0 and cols_count > 0:
                break
            else:
                print("Размеры сетки должны быть положительными.")
        except ValueError:
            print("Ошибка: требуется ввести целое число.")

    base_data = np.random.randint(0, 2, size=(rows_count, cols_count))
    return base_data, rows_count, cols_count


def add_parity_column(source_data, r, c):
    """
    Рассчитывает контрольный бит для каждой строки и добавляет новый столбец.
    """
    check_vector = np.zeros((r, 1), dtype=int)

    for idx in range(r):
        if np.sum(source_data[idx]) % 2 != 0:
            check_vector[idx] = 1

    return np.hstack((source_data, check_vector))

try:
    table, n_rows, m_cols = create_binary_array()

    updated_table = add_parity_column(table, n_rows, m_cols)

    print("\nСгенерированная матрица:")
    print(table)

    with open("output.txt", "w", encoding="UTF-8") as out_file:
        out_file.write("Первоначальный набор данных:\n")
        np.savetxt(out_file, table, fmt="%d")

        out_file.write(f"\nМодифицированная матрица (добавлен столбец №{m_cols + 1}):\n")
        np.savetxt(out_file, updated_table, fmt="%d")

    print(f"Данные успешно экспортированы в файл ")
    print("Результирующая матрица:")
    print(updated_table)

except Exception as err:
    print(f"В процессе работы возникла непредвиденная ситуация: {err}")