def add_session(sessions, movies, halls):
    if not movies:
        print("Ошибка: нет доступных фильмов. Сначала добавьте фильм.")
        return

    if not halls:
        print("Ошибка: нет доступных кинозалов. Сначала добавьте зал.")
        return

    print("\nДоступные фильмы:")
    for movie in movies:
        print(f"ID: {movie['id']} — {movie['title']}")

    movie_id_input = input("Введите ID фильма: ").strip()
    if not movie_id_input.isdigit():
        print("Ошибка: ID фильма должен быть числом.")
        return
    movie_id = int(movie_id_input)

    if not any(m["id"] == movie_id for m in movies):
        print(f"Ошибка: фильм с ID {movie_id} не найден.")
        return

    print("\nДоступные кинозалы:")
    for hall in halls:
        print(f"ID: {hall['id']} — {hall['name']}")

    hall_id_input = input("Введите ID кинозала: ").strip()
    if not hall_id_input.isdigit():
        print("Ошибка: ID зала должен быть числом.")
        return
    hall_id = int(hall_id_input)

    if not any(h["id"] == hall_id for h in halls):
        print(f"Ошибка: кинозал с ID {hall_id} не найден.")
        return

    date = input("Введите дату сеанса (ГГГГ-ММ-ДД): ").strip()
    if not date:
        print("Ошибка: дата сеанса не может быть пустой.")
        return

    time = input("Введите время сеанса (ЧЧ:ММ): ").strip()
    if not time:
        print("Ошибка: время сеанса не может быть пустым.")
        return

    session_id = 1 if not sessions else sessions[-1]["id"] + 1
    sessions.append({
        "id": session_id,
        "movie_id": movie_id,
        "hall_id": hall_id,
        "date": date,
        "time": time
    })
    print(f"Сеанс успешно создан (ID: {session_id}).")
def show_sessions(sessions, movies, halls):
    if not sessions:
        print("Расписание сеансов пусто.")
        return

    print("\n--- Расписание сеансов ---")
    for session in sessions:
        movie_title = "Неизвестный фильм"
        for movie in movies:
            if movie["id"] == session["movie_id"]:
                movie_title = movie["title"]
                break

        hall_name = "Неизвестный зал"
        for hall in halls:
            if hall["id"] == session["hall_id"]:
                hall_name = hall["name"]
                break

        print(
            f"ID сеанса: {session['id']} | Фильм: {movie_title} | "
            f"Зал: {hall_name} | Дата: {session['date']} | Время: {session['time']}"
        )
