import os
import csv


def get_files_count():
    folder_path = input("Введите путь к директории (или '.'): ")
    if os.path.exists(folder_path):
        files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]
        for i, name in enumerate(sorted(files), 1):
            print(f"{i}. {name}")
        print(f"Всего файлов в директории: {len(files)}")
    else:
        print("Ошибка: путь не найден.")


def create_initial_csv(file_name):
    rows = [
        {"№": 1, "наименование блюда": "Борщ", "количество в граммах": 300,
         "время подачи": "12:00", "время замены": "14:00", "остаток": 5},
        {"№": 2, "наименование блюда": "Плов", "количество в граммах": 250,
         "время подачи": "13:00", "время замены": "15:30", "остаток": 0}
    ]
    with open(file_name, "w", encoding="utf-8", newline='') as f:
        fieldnames = ["№", "наименование блюда", "количество в граммах", "время подачи", "время замены", "остаток"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def load_data(file_name):
    if not os.path.exists(file_name):
        create_initial_csv(file_name)

    data = []
    with open(file_name, "r", encoding="utf-8", newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            row['№'] = int(row['№'])
            row['количество в граммах'] = int(row['количество в граммах'])
            row['остаток'] = int(row['остаток'])
            data.append(row)
    return data


def save_data(data, file_name):
    with open(file_name, "w", encoding="utf-8", newline='') as f:
        fieldnames = ["№", "наименование блюда", "количество в граммах", "время подачи", "время замены", "остаток"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    print("Данные успешно сохранены.")


def add_entry(data):
    try:
        new_id = len(data) + 1
        name = input("Название блюда: ")
        weight = int(input("Вес в граммах (только число): ").replace("г", "").strip())
        time_in = input("Время подачи: ")
        time_out = input("Время замены: ")
        stock = int(input("Остаток (только число): ").replace("шт", "").strip())

        data.append({
            "№": new_id, "наименование блюда": name, "количество в граммах": weight,
            "время подачи": time_in, "время замены": time_out, "остаток": stock
        })
        return data
    except ValueError:
        print("Ошибка: в полях №, Вес и Остаток должны быть только числа!")
        return data


filename = "data.csv"
running = True

while running:
    print("\nМЕНЮ")
    print("1. Количество файлов в папке")
    print("2. Вывести всё меню столовой")
    print("3. Сортировка по названию")
    print("4. Сортировка по весу")
    print("5. Фильтр: Блюда в наличии (остаток > 0)")
    print("6. Добавить новое блюдо и сохранить")
    print("7. Выход")

    try:
        choice = int(input("Выберите пункт (1-7): "))
        match choice:
            case 1:
                get_files_count()
            case 2:
                items = load_data(filename)
                print(f"{'№':<3} | {'Наименование':<25} | {'Вес':<7} | {'Остаток'}")
                for row in items:
                    print(
                        f"{row['№']:<3} | {row['наименование блюда']:<25} | {row['количество в граммах']:<5}г | {row['остаток']} шт.")
            case 3:
                items = load_data(filename)
                res = sorted(items, key=lambda x: x["наименование блюда"])
                print("\nСортировка по названию")
                for row in res:
                    print(
                        f"{row['№']:<3} | {row['наименование блюда']:<25} | {row['количество в граммах']:<5}г | {row['остаток']} шт.")
            case 4:
                items = load_data(filename)
                res = sorted(items, key=lambda x: x["количество в граммах"])
                print("\nСортировка по весу")
                for row in res:
                    print(
                        f"{row['№']:<3} | {row['наименование блюда']:<25} | {row['количество в граммах']:<5}г | {row['остаток']} шт.")
            case 5:
                items = load_data(filename)
                res = [x for x in items if x["остаток"] > 0]
                print("\nБлюда в наличии")
                for row in res:
                    print(
                        f"{row['№']:<3} | {row['наименование блюда']:<25} | {row['количество в граммах']:<5}г | {row['остаток']} шт.")
            case 6:
                items = load_data(filename)
                items = add_entry(items)
                save_data(items, filename)
            case 7:
                running = False
    except ValueError:
        print("Введите число от 1 до 7.")

print("Программа завершена.")