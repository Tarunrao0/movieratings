from database import get_db, init_db

def create_user(username):
    with get_db() as conn:
        conn.execute(
            "INSERT OR IGNORE INTO users(username) VALUES(?)",
            (username,)
        )
        conn.commit()

def add_movie(title, year):
    with get_db() as conn:
        conn.execute(
            "INSERT OR REPLACE INTO movies(title, year) VALUES(?, ?)",
            (title, year)
        )
        conn.commit()

def rate_movie(username, title, year, rating):
    with get_db() as conn:
        user = conn.execute("SELECT id FROM users WHERE username=?", (username,)).fetchone()
        movie = conn.execute("SELECT id FROM movies WHERE title=? AND year=?", (title, year)).fetchone()

        if not user: raise Exception("User does not exist.")
        if not movie: raise Exception("Movie does not exist.")

        conn.execute(
            "INSERT OR REPLACE INTO ratings(user_id, movie_id, rating) VALUES(?, ?, ?)",
            (user["id"], movie["id"], rating)
        )
        conn.commit()

def list_top_movies():
    with get_db() as conn:
        rows = conn.execute("""
            SELECT movies.title, movies.year, AVG(ratings.rating) as avg_rating
            FROM ratings
            JOIN movies ON movies.id = ratings.movie_id
            GROUP BY movie_id
            ORDER BY avg_rating DESC
            LIMIT 5
        """).fetchall()

        print("\nTop Movies:")
        for r in rows:
            print(f"{r['title']} ({r['year']}): {r['avg_rating']:.2f}")

def list_user_history(username):
    with get_db() as conn:
        rows = conn.execute("""
            SELECT movies.title, movies.year, ratings.rating, ratings.rated_at
            FROM ratings
            JOIN users ON ratings.user_id = users.id
            JOIN movies ON ratings.movie_id = movies.id
            WHERE users.username=?
            ORDER BY ratings.rated_at DESC
        """, (username,)).fetchall()

        print(f"\nRating history for {username}:")
        for r in rows:
            print(f"{r['title']} ({r['year']}): {r['rating']} stars at {r['rated_at']}")

if __name__ == "__main__":
    init_db()

    create_user("tarun")
    create_user("alice")

    add_movie("Interstellar", 2014)
    add_movie("Inception", 2010)
    add_movie("Dune", 2021)

    rate_movie("tarun", "Interstellar", 2014, 9)
    rate_movie("tarun", "Inception", 2010, 10)
    rate_movie("alice", "Dune", 2021, 8)

    list_top_movies()
    list_user_history("tarun")
