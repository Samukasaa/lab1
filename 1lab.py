import re
from datetime import datetime


class MenuItem:
    """Класс, представляющий объект 'Блюдо меню'."""

    def __init__(self, obj_type: str, name: str, price: float, cook_time: str):
        """
        Инициализация объекта меню.
        """
        self.obj_type = obj_type
        self.name = name
        self.price = price
        self.cook_time = cook_time

    def __str__(self) -> str:
        """Возвращает строковое представление объекта для вывода."""
        return (f"Объект: {self.obj_type}\n"
                f"Название: {self.name}\n"
                f"Цена: {self.price}\n"
                f"Время: {self.cook_time}")


def parse_menu_string(input_string: str) -> MenuItem:
    """
    Разбирает входную строку и создает объект MenuItem.
    Поддерживает кириллицу в названии типа объекта.
    """
    # [\wа-яА-ЯёЁ]+ - позволяет использовать русские буквы для типа объекта
    # "([^"]+)"    - название в кавычках (поддерживает любой текст внутри)
    # ([\d.]+)     - цена
    # (\d{2}:\d{2})- время
    pattern = r'^([\wа-яА-ЯёЁ]+)\s+"([^"]+)"\s+([\d.]+)\s+(\d{2}:\d{2})$'

    match = re.match(pattern, input_string.strip())

    if not match:
        raise ValueError("Ошибка формата входной строки.")

    obj_type = match.group(1)
    name = match.group(2)

    try:
        price = float(match.group(3))
    except ValueError:
        raise ValueError("Цена должна быть дробным числом.")

    cook_time = match.group(4)

    try:
        datetime.strptime(cook_time, "%H:%M")
    except ValueError:
        raise ValueError("Некорректный формат времени (ожидается ЧЧ:ММ).")

    return MenuItem(obj_type, name, price, cook_time)


def main():
    """Точка входа в программу."""
    print("--- Практическая работа 1 ---")
    print("Пример ввода: Меню \"Борщ\" 150.50 00:30")
    print("Введите описание объекта:")

    user_input = input("> ")

    try:
        item = parse_menu_string(user_input)
        print("\nУспешно созданный объект:")
        print(item)
    except ValueError as e:
        print(f"\nОшибка: {e}")


if __name__ == "__main__":
    # Устанавливаем кодировку для корректного вывода в консоль Windows
    import sys

    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding='utf-8')
    main()