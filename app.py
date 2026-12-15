from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Пока храним фильмы в обычном списке (без базы данных).
movies = [
    {"id": 1, "title": "Интерстеллар", "genre": "Фантастика", "year": 2014},
    {"id": 2, "title": "Начало", "genre": "Фантастика", "year": 2010},
]
next_id = 3


@app.route("/")
def index():
    search = request.args.get("search", "").strip()
    if search:
        shown_movies = [
            movie for movie in movies
            if search.casefold() in movie["title"].casefold()
        ]
    else:
        shown_movies = movies
    return render_template("index.html", movies=shown_movies, search=search)


@app.route("/add", methods=["GET", "POST"])
def add_movie():
    global next_id
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        genre = request.form.get("genre", "").strip()
        year_text = request.form.get("year", "").strip()

        if title and genre and year_text.isdigit():
            movies.append({
                "id": next_id,
                "title": title,
                "genre": genre,
                "year": int(year_text),
            })
            next_id += 1
            return redirect(url_for("index"))

    return render_template("add.html")


@app.route("/edit/<int:movie_id>", methods=["GET", "POST"])
def edit_movie(movie_id):
    movie = next((item for item in movies if item["id"] == movie_id), None)
    if movie is None:
        return "Фильм не найден", 404

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        genre = request.form.get("genre", "").strip()
        year_text = request.form.get("year", "").strip()

        if title and genre and year_text.isdigit():
            movie["title"] = title
            movie["genre"] = genre
            movie["year"] = int(year_text)
            return redirect(url_for("index"))

    return render_template("edit.html", movie=movie)


@app.route("/delete/<int:movie_id>", methods=["POST"])
def delete_movie(movie_id):
    global movies
    movies = [movie for movie in movies if movie["id"] != movie_id]
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
