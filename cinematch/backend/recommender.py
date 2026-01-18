from database import get_db_connection

def recommend_movies(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    user = cursor.execute(
        "SELECT preferred_genre, preferred_language FROM users WHERE id=?",
        (user_id,)
    ).fetchone()

    if not user:
        return []

    movies = cursor.execute("""
        SELECT * FROM movies
        WHERE genre=? AND language=?
        ORDER BY rating DESC
    """, (user["preferred_genre"], user["preferred_language"])).fetchall()

    conn.close()
    return [dict(movie) for movie in movies]
