from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, get_db_connection

app = Flask(__name__)
app.secret_key = "watchdeck-secret-key"

# Initialize Database
init_db()


@app.route("/")
def dashboard():

    connection = get_db_connection()

    total_episodes_watched = connection.execute(
      "SELECT SUM(current_episode) FROM entertainment"
    ).fetchone()[0] or 0

    total_titles = connection.execute(
        "SELECT COUNT(*) FROM entertainment"
    ).fetchone()[0]

    completed = connection.execute(
        "SELECT COUNT(*) FROM entertainment WHERE status = 'completed'"
    ).fetchone()[0]
    

    watching = connection.execute(
        "SELECT COUNT(*) FROM entertainment WHERE status = 'watching'"
    ).fetchone()[0]

    currently_watching = connection.execute(
        "SELECT * FROM entertainment WHERE status = 'watching' ORDER BY date_added DESC"
    ).fetchall()

    watchlist = connection.execute(
        "SELECT COUNT(*) FROM entertainment WHERE status = 'watchlist'"
    ).fetchone()[0]

    watchlist_titles = connection.execute(
        "SELECT * FROM entertainment WHERE status = 'watchlist' ORDER BY date_added DESC"
    ).fetchall()

    movies = connection.execute(
        "SELECT COUNT(*) FROM entertainment WHERE content_type = 'Movie'"
    ).fetchone()[0]

    tv_shows = connection.execute(
        "SELECT COUNT(*) FROM entertainment WHERE content_type = 'TV Show'"
    ).fetchone()[0]

    anime = connection.execute(
        "SELECT COUNT(*) FROM entertainment WHERE content_type = 'Anime'"
    ).fetchone()[0]

    monthly_activity = connection.execute("""
        SELECT
            strftime('%m', date_added) AS month,
            COUNT(*) AS total
        FROM entertainment
        GROUP BY strftime('%m', date_added)
        ORDER BY month
    """).fetchall()

    activity_data = [0] * 12

    for row in monthly_activity:
        month_index = int(row["month"]) - 1
        activity_data[month_index] = row["total"]

    connection.close()

    return render_template(
        "dashboard.html",
        total_titles=total_titles,
        completed=completed,
        watching=watching,
        watchlist=watchlist,
        watchlist_titles=watchlist_titles,
        currently_watching=currently_watching,
        movies=movies,
        tv_shows=tv_shows,
        anime=anime,
        total_episodes_watched=total_episodes_watched,
        activity_data=activity_data
    )

@app.route("/library")
def library():

    connection = get_db_connection()

    titles = connection.execute(
        "SELECT * FROM entertainment ORDER BY date_added DESC"
    ).fetchall()

    connection.close()

    return render_template("library.html", titles=titles)

@app.route("/edit/<int:title_id>", methods=["GET", "POST"])
def edit_content(title_id):

    connection = get_db_connection()

    title = connection.execute(
        "SELECT * FROM entertainment WHERE id = ?",
        (title_id,)
    ).fetchone()

    if title is None:
        connection.close()
        return redirect(url_for("library"))

    if request.method == "POST":

        connection.execute("""
            UPDATE entertainment
            SET
                title = ?,
                content_type = ?,
                genre = ?,
                release_year = ?,
                status = ?,
                rating = ?,
                poster_url = ?,
                total_seasons = ?,
                total_episodes = ?,
                current_season = ?,
                current_episode = ?,
                description = ?
            WHERE id = ?
        """, (
            request.form.get("title"),
            request.form.get("content_type"),
            request.form.get("genre") or None,
            int(request.form.get("release_year")) if request.form.get("release_year") else None,
            request.form.get("status"),
            float(request.form.get("rating")) if request.form.get("rating") else None,
            request.form.get("poster_url") or None,
            int(request.form.get("total_seasons")) if request.form.get("total_seasons") else None,
            int(request.form.get("total_episodes")) if request.form.get("total_episodes") else None,
            int(request.form.get("current_season")) if request.form.get("current_season") else 0,
            int(request.form.get("current_episode")) if request.form.get("current_episode") else 0,
            request.form.get("description") or None,
            title_id
        ))

        connection.commit()
        connection.close()

        return redirect(url_for("library"))

    connection.close()

    return render_template("edit_content.html", title=title)

@app.route("/delete/<int:title_id>", methods=["POST"])
def delete_content(title_id):

    connection = get_db_connection()

    connection.execute(
        "DELETE FROM entertainment WHERE id = ?",
        (title_id,)
    )

    connection.commit()
    connection.close()

    return redirect(url_for("library"))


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
        current_season = request.form.get("current_season")
        current_episode = request.form.get("current_episode")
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
                current_season,
                current_episode,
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
            int(current_season) if current_season else 0,
            int(current_episode) if current_episode else 0,
            description
        ))

        connection.commit()
        connection.close()

        flash("Title added successfully!", "success")

        return redirect(url_for("dashboard"))

    return render_template("add_content.html")


if __name__ == "__main__":
   app.run(debug=True, port=5001)