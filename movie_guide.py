def movie_guide():
    print("The movie guide application")
    print()
    print("Command menu")
    print("list --> List all movies")
    print("add --> Add a movie")
    print("delete --> Delete a movie")
    print("exit --> Close the application")
    print()


def list_movies(movie_list):
    for i, movie in enumerate(movie_list, start=1):
        print(f"{i}. {movie}")
    print()


def add_movie(movie_list):
    movie = input("Name: ")
    movie_list.append(movie)
    print(f"{movie} was added.\n")


def delete_movie(movie_list):
    number = int(input("Number: "))
    if number < 1 or number > len(movie_list):
        print("Invalid movie number.\n")
    else:
        movie = movie_list.pop(number - 1)
        print(f"{movie} was deleted.\n")


def main():
    movie_list = ["Lethal Weapon 1", "Jurassic Park", "Spider-man"]
    movie_guide()

    while True:
        command = input("Command: ").lower()
        if command == "list":
            list_movies(movie_list)
        elif command == "add":
            add_movie(movie_list)
        elif command == "delete":
            delete_movie(movie_list)
        elif command == "exit":
            break
        else:
            print("Not a valid command, please try again.\n")

    print("bye")


if __name__ == "__main__":
    main()
