def add_booking(bookings, sessions, halls):
    if not sessions:
        print("Ошибка: нет доступных сеансов для бронирования.")
        return

    print("\nДоступные сеансы:")
    for session in sessions:
        print(
            f"ID сеанса: {session['id']} | ID фильма: {session['movie_id']} | "
            f"ID зала: {session['hall_id']} | {session['date']} {session['time']}"
        )

    session_id_input = input("Введите ID сеанса: ").strip()
    if not session_id_input.isdigit():
        print("Ошибка: ID сеанса должен быть числом.")
        return
    session_id = int(session_id_input)

    selected_session = next((s for s in sessions if s["id"] == session_id), None)
    if not selected_session:
        print(f"Ошибка: сеанс с ID {session_id} не найден.")
        return

    selected_hall = next((h for h in halls if h["id"] == selected_session["hall_id"]), None)
    if not selected_hall:
        print("Ошибка: зал для этого сеанса не найден.")
        return

    customer_name = input("Введите имя клиента: ").strip()
    if not customer_name:
        print("Ошибка: имя клиента не может быть пустым.")
        return

    max_rows = selected_hall["rows"]
    max_seats = selected_hall["seats_per_row"]
    print(f"В зале '{selected_hall['name']}' доступно рядов: {max_rows}, мест в ряду: {max_seats}.")

    row_input = input("Введите номер ряда: ").strip()
    if not row_input.isdigit():
        print("Ошибка: номер ряда должен быть числом.")
        return
    row = int(row_input)

    if row < 1 or row > max_rows:
        print(f"Ошибка: номер ряда должен быть от 1 до {max_rows}.")
        return

    seat_input = input("Введите номер места: ").strip()
    if not seat_input.isdigit():
        print("Ошибка: номер места должен быть числом.")
        return
    seat = int(seat_input)

    if seat < 1 or seat > max_seats:
        print(f"Ошибка: номер места должен быть от 1 до {max_seats}.")
        return

    for booking in bookings:
        if (
            booking["session_id"] == session_id
            and booking["row"] == row
            and booking["seat"] == seat
        ):
            print(f"Ошибка: место {seat} в ряду {row} на этот сеанс уже забронировано.")
            return

    booking_id = 1 if not bookings else bookings[-1]["id"] + 1
    bookings.append({
        "id": booking_id,
        "session_id": session_id,
        "customer_name": customer_name,
        "row": row,
        "seat": seat
    })
    print(f"Бронирование успешно оформлено (ID: {booking_id}) на имя {customer_name}.")
def show_bookings(bookings, sessions):
    if not bookings:
        print("Список бронирований пуст.")
        return

    print("\n--- Список бронирований ---")
    for booking in bookings:
        session_info = f"ID {booking['session_id']}"
        for session in sessions:
            if session["id"] == booking["session_id"]:
                session_info = f"ID {session['id']} ({session['date']} {session['time']})"
                break

        print(
            f"ID брони: {booking['id']} | Сеанс: {session_info} | "
            f"Клиент: {booking['customer_name']} | Ряд: {booking['row']}, Место: {booking['seat']}"
        )
def cancel_booking(bookings):
    if not bookings:
        print("Список бронирований пуст. Отменять нечего.")
        return

    print("\nТекущие бронирования:")
    for booking in bookings:
        print(
            f"ID: {booking['id']} | Сеанс ID: {booking['session_id']} | "
            f"Клиент: {booking['customer_name']} | Ряд: {booking['row']}, Место: {booking['seat']}"
        )

    id_input = input("\nВведите ID бронирования для отмены: ").strip()
    if not id_input.isdigit():
        print("Ошибка: ID бронирования должен быть числом.")
        return
    booking_id = int(id_input)

    for booking in bookings:
        if booking["id"] == booking_id:
            bookings.remove(booking)
            print(f"Бронирование с ID {booking_id} успешно отменено.")
            return

    print(f"Ошибка: бронирование с ID {booking_id} не найдено.")
