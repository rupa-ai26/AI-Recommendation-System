movies = {
    "Action" : ["avengers", "john wick", "mad max"],
    "Comedy" : ["jumanji", "home alone"],
    "Horror" : ["conjuring", "annabelle"]

} 
print("Available Genres:")
for genre in movies:
    print("-", genre)
choice = input("enter your favorite genre:").capitalize()
if choice in movies:
    print("recommended movies for you:")
    
    for movie in movies[choice]:
        print(movie)
else:
    print("Sorry! Genre not found")