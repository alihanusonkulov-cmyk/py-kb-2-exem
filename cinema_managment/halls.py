def add_hall(halls):
    name = input("Введите название зала: ").strip()
    if not name:
        print("Ошибка: название зала не может быть пустым.")
        return

    rows_input = input("Введите количество рядов: ").strip()
    if not rows_input.isdigit() or int(rows_input) <= 0:
        print("Ошибка: количество рядов должно быть положительным числом.")
        return

    seats_input = input("Введите количество мест в каждом ряду: ").strip()
    if not seats_input.isdigit() or int(seats_input) <= 0:
        print("Ошибка: количество мест должно быть положительным числом.")
        return

    rows = int(rows_input)
    seats_per_row = int(seats_input)
    hall_id = 1 if not halls else halls[-1]["id"] + 1

    halls.append({
        "id": hall_id,
        "name": name,
        "rows": rows,
        "seats_per_row": seats_per_row
    })
    print(f"Кинозал '{name}' успешно добавлен (ID: {hall_id}).")
def show_halls(halls):
    if not halls:
        print("Список кинозалов пуст.")
        return

    print("\n--- Список кинозалов ---")
    for hall in halls:
        capacity = hall["rows"] * hall["seats_per_row"]
        print(
            f"ID: {hall['id']} | Название: {hall['name']} | "
            f"Рядов: {hall['rows']}, мест в ряду: {hall['seats_per_row']} "
            f"(Всего мест: {capacity})"
        )
