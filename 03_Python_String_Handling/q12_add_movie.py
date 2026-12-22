# 12. Add a new movie to the list.

movies = ["Inception", "Interstellar", "3 Idiots", "The Dark Knight", "Avengers: Endgame"]
new_movie = input("Enter a new movie to add: ").strip()

if new_movie:
    movies.append(new_movie)
print("Updated movies list:", movies)
