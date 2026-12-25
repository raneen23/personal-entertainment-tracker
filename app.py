from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, get_db_connection

app = Flask(__name__)
app.secret_key = "watchdeck-secret-key"

# Initialize Database
init_db()


@app.route("/")
def dashboard():

    connection = get_db_connection()

    total_titles = connection.execute(
        "SELECT COUNT(*) FROM entertainment"
    ).fetchone()[0]

    completed = connection.execute(
        "SELECT COUNT(*) FROM entertainment WHERE status = 'completed'"
    ).fetchone()[0]

    watching = connection.execute(
        "SELECT COUNT(*) FROM entertainment WHERE status = 'watching'"
    ).fetchone()[0]

    watchlist = connection.execute(
        "SELECT COUNT(*) FROM entertainment WHERE status = 'watchlist'"
    ).fetchone()[0]

    connection.close()

    return render_template(
        "dashboard.html",
        total_titles=total_titles,
        completed=completed,
        watching=watching,
        watchlist=watchlist
    )

@app.route("/library")
def library():

    connection = get_db_connection()

    titles = connection.execute(
        "SELECT * FROM entertainment ORDER BY date_added DESC"
    ).fetchall()

    connection.close()

    return render_template("library.html", titles=titles)


@app.route("/add", methods=["GET", "POST"])
def add_content():

    if request.method == "POST":

        title = request.form.get("title")
        content_type = request.form.get("content_type")
        genre = request.form.get("genre")
        release_year = request.form.get("release_year")
        status = request.form.get("status")
        rating = request.form.get("rating")
        poster_url = request.form.get("poster_url")
        total_seasons = request.form.get("total_seasons")
        total_episodes = request.form.get("total_episodes")
        description = request.form.get("description")

        connection = get_db_connection()

        connection.execute("""
            INSERT INTO entertainment (
                title,
                content_type,
                genre,
                release_year,
                status,
                rating,
                poster_url,
                total_seasons,
                total_episodes,
                description
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            title,
            content_type,
            genre,
            int(release_year) if release_year else None,
            status,
            float(rating) if rating else None,
            poster_url,
            int(total_seasons) if total_seasons else None,
            int(total_episodes) if total_episodes else None,
            description
        ))

        connection.commit()
        connection.close()

        flash("Title added successfully!", "success")

        return redirect(url_for("dashboard"))

    return render_template("add_content.html")


if __name__ == "__main__":
   app.run(debug=True, port=5001)