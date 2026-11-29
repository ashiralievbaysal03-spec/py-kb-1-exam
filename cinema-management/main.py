def add_movie(movies):
    title = input("Title: ")
    genre = input("Genre: ")
    duration = input("Duration: ")

    if not title or not duration.isdigit() or int(duration) <= 0:
        print("Wrong input!")
        return

    movie = {
        "id": len(movies) + 1,
        "title": title,
        "genre": genre,
        "duration": int(duration)
    }

    movies.append(movie)
    print("Movie added!")


def show_movies(movies):
    for movie in movies:
        print(movie)


def delete_movie(movies):
    show_movies(movies)

    movie_id = input("Enter ID: ")

    for movie in movies:
        if str(movie["id"]) == movie_id:
            movies.remove(movie)
            print("Deleted!")
            return

    print("Not found!")