#1. Write a Python program to read the file move.csv and print the first 5 rows.

from csv import DictReader

fr=open("work_home\\task27_3-3-26\move.csv")

data=list(DictReader(fr))

print(data)

print(data[:5])



# 2. Write a program to count how many movie records are present in move.csv (excluding the header).


# 3. Write a program to read the header row from move.csv and print all column names.


# 4. Accept a year from the user and display all movie titles released in that year from move.csv.


# 5. Read move.csv and print the movie with the highest rating.


# 6. Accept a genre from the user (e.g., Action, Drama, Romance) and print all matching movies from move.csv.


# 7. Create a new CSV file named top_rated.csv and write all movies from move.csv with a rating greater than 8.0.


# 8. Read move.csv, calculate how many movies are in each genre (Movie Categories), and write the output into genre_count.txt.


# 9. Read all movies from move.csv and write them into sorted_movies.csv sorted in descending order of rating.


# 10. Read move.csv and print all rows where any field i