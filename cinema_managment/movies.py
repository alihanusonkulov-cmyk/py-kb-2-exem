def add_movie(movies):
    title = input("Введите название фильма: ").strip()
    if not title:
        print("Ошибка: название фильма не может быть пустым.")
        return

    genre = input("Введите жанр фильма: ").strip()
    if not genre:
        print("Ошибка: жанр фильма не может быть пустым.")
        return

    duration_input = input("Введите продолжительность (в минутах): ").strip()
    if not duration_input.isdigit() or int(duration_input) <= 0:
        print("Ошибка: продолжительность должна быть положительным числом.")
        return

    duration = int(duration_input)
    movie_id = 1 if not movies else movies[-1]["id"] + 1

    movies.append({
        "id": movie_id,
        "title": title,
        "genre": genre,
        "duration": duration
    })
    print(f"Фильм '{title}' успешно добавлен (ID: {movie_id}).")
def show_movies(movies):
    if not movies:
        print("Список фильмов пуст.")
        return

    print("\n--- Список фильмов ---")
    for movie in movies:
        print(
            f"ID: {movie['id']} | Название: {movie['title']} | "
            f"Жанр: {movie['genre']} | Длительность: {movie['duration']} мин."
        )
def delete_movie(movies):
    if not movies:
        print("Список фильмов пуст. Удалять нечего.")
        return

    show_movies(movies)
    id_input = input("\nВведите ID фильма для удаления: ").strip()
    if not id_input.isdigit():
        print("Ошибка: ID должен быть числом.")
        return

    movie_id = int(id_input)
    for movie in movies:
        if movie["id"] == movie_id:
            movies.remove(movie)
            print(f"Фильм '{movie['title']}' (ID: {movie_id}) успешно удалён.")
            return

    print(f"Ошибка: фильм с ID {movie_id} не найден.")
