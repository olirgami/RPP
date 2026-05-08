import os
import csv

class MenuItem:
    def __init__(self, id, name, weight, time_in, time_out, stock):
        object.__setattr__(self, '_data', {
            "id": id,
            "name": name,
            "weight": weight,
            "time_in": time_in,
            "time_out": time_out,
            "stock": stock
        })

    def __setattr__(self, key, value):
        if key == "_data":
            object.__setattr__(self, key, value)
        elif key in self._data:
            if key in ['weight', 'stock', 'id']:
                try:
                    self._data[key] = int(value)
                except (ValueError, TypeError):
                    raise ValueError(f"{key} должен быть числом")
            else:
                self._data[key] = value
        else:
            raise AttributeError(f"Создание нового атрибута {key} запрещено")

    def __repr__(self):
        return f"MenuItem({self._data['id']}, {self._data['name']}, {self._data['weight']}г, остаток: {self._data['stock']} шт.)"

    def __getitem__(self, key):
        return self._data[key]

    def __setitem__(self, key, value):
        self.__setattr__(key, value)

class Menu:
    def __init__(self, filename="data.csv"):
        object.__setattr__(self, 'filename', filename)
        object.__setattr__(self, '_items', [])
        self._load_data()

    def __setattr__(self, key, value):
        if key in ("filename", "_items"):
            object.__setattr__(self, key, value)
        else:
            raise AttributeError(f"Изменение {key} запрещено")

    def __repr__(self):
        return f"Menu({len(self._items)} блюд)"

    def __getitem__(self, index):
        return self._items[index]

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items)

    def __contains__(self, name):
        return any(item["name"] == name for item in self._items)

    def _load_data(self):
        if not os.path.exists(self.filename):
            self._create_initial_csv()
        with open(self.filename, "r", encoding="utf-8", newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                item = MenuItem(
                    id=int(row['№']),
                    name=row['наименование блюда'],
                    weight=int(row['количество в граммах']),
                    time_in=row['время подачи'],
                    time_out=row['время замены'],
                    stock=int(row['остаток'])
                )
                self._items.append(item)

    def _create_initial_csv(self):
        rows = [
            {"№": 1, "наименование блюда": "Борщ", "количество в граммах": 300,
             "время подачи": "12:00", "время замены": "14:00", "остаток": 5},
            {"№": 2, "наименование блюда": "Плов", "количество в граммах": 250,
             "время подачи": "13:00", "время замены": "15:30", "остаток": 0}
        ]
        with open(self.filename, "w", encoding="utf-8", newline='') as f:
            fieldnames = ["№", "наименование блюда", "количество в граммах", "время подачи", "время замены", "остаток"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

    def save(self):
        with open(self.filename, "w", encoding="utf-8", newline='') as f:
            fieldnames = ["№", "наименование блюда", "количество в граммах", "время подачи", "время замены", "остаток"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for item in self._items:
                writer.writerow({
                    "№": item["id"],
                    "наименование блюда": item["name"],
                    "количество в граммах": item["weight"],
                    "время подачи": item["time_in"],
                    "время замены": item["time_out"],
                    "остаток": item["stock"]
                })

    def add_item(self, name, weight, time_in, time_out, stock):
        new_id = len(self._items) + 1
        item = MenuItem(new_id, name, weight, time_in, time_out, stock)
        self._items.append(item)
        return item

    @staticmethod
    def get_files_count():
        folder_path = input("Введите путь к директории (или '.'): ").strip(' "')
        if os.path.exists(folder_path):
            files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]
            for i, name in enumerate(sorted(files), 1):
                print(f"{i}. {name}")
            print(f"Всего файлов в директории: {len(files)}")
        else:
            print("Ошибка: путь не найден.")

class SpecialOfferMenu(Menu):
    def __init__(self, filename="data.csv"):
        super().__init__(filename)

    def get_low_stock_dishes(self):
        for item in self._items:
            if 0 < item["stock"] < 3:
                yield item

def get_items_in_stock(menu):
    for item in menu:
        if item["stock"] > 0:
            yield item

def get_sorted_by_name(menu):
    sorted_items = sorted(menu, key=lambda x: x["name"])
    for item in sorted_items:
        yield item

def main():
    menu = Menu("data.csv")
    special_menu = SpecialOfferMenu("data.csv")

    while True:
        print("МЕНЮ")
        print("1. Количество файлов в папке")
        print("2. Вывести всё меню")
        print("3. Сортировка по названию")
        print("4. Сортировка по весу")
        print("5. Блюда в наличии")
        print("6. Добавить новое блюдо")
        print("7. Проверка доступа по индексу")
        print("8. Акции: заканчивающиеся блюда")
        print("9. Выход")

        try:
            choice = int(input("Выберите пункт (1-9): "))

            if choice == 1:
                Menu.get_files_count()
            elif choice == 2:
                print(f"\n{'№':<3} | {'Наименование':<25} | {'Вес':<6} | {'Остаток':<6}")
                for item in menu:
                    print(f"{item['id']:<3} | {item['name']:<25} | {item['weight']:<4}г | {item['stock']:<5}шт")
            elif choice == 3:
                print("\nСортировка по названию:")
                for item in get_sorted_by_name(menu):
                    print(f"{item['id']:<3} | {item['name']:<25} | {item['weight']:<4}г | {item['stock']:<5}шт")
            elif choice == 4:
                print("\nСортировка по весу:")
                for item in sorted(menu, key=lambda x: x["weight"]):
                    print(f"{item['id']:<3} | {item['name']:<25} | {item['weight']:<4}г | {item['stock']:<5}шт")
            elif choice == 5:
                print("\nБлюда в наличии:")
                for item in get_items_in_stock(menu):
                    print(f"{item['id']:<3} | {item['name']:<25} | {item['weight']:<4}г | {item['stock']:<5}шт")
            elif choice == 6:
                try:
                    name = input("Название: ")
                    weight = int(input("Вес: "))
                    t_in = input("Время подачи: ")
                    t_out = input("Время замены: ")
                    stock = int(input("Остаток: "))
                    menu.add_item(name, weight, t_in, t_out, stock)
                    menu.save()
                    special_menu = SpecialOfferMenu("data.csv")
                    print("Добавлено.")
                except ValueError as e:
                    print(f"Ошибка: {e}")
            elif choice == 7:
                try:
                    idx = int(input("Индекс: "))
                    print(f"Результат: {menu[idx]}")
                except IndexError:
                    print("Нет такого индекса")
            elif choice == 8:
                print("\nСРОЧНО К ПРОДАЖЕ (остаток < 3):")
                found = False
                for item in special_menu.get_low_stock_dishes():
                    print(f"АКЦИЯ! {item['name']:<20} | Осталось: {item['stock']} шт.")
                    found = True
                if not found:
                    print("Таких блюд нет.")
            elif choice == 9:
                break
        except ValueError:
            print("Введите число 1-9.")

if __name__ == "__main__":
    main()

    # обновление

    # Новое обновление


# Изменение в клоне
# Изменение в оригинале
