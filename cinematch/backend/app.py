from flask import Flask, request, jsonify
from database import create_tables, get_db_connection
from sentiment import analyze_sentiment
from recommender import recommend_movies
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)   # ⭐ THIS LINE FIXES EVERYTHING


create_tables()

# ---------------- USER REGISTER ----------------
@app.route("/register", methods=["POST"])
def register():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO users (name, email, password, preferred_genre, preferred_language)
        VALUES (?, ?, ?, ?, ?)
    """, (
        data["name"],
        data["email"],
        data["password"],
        data["genre"],
        data["language"]
    ))

    conn.commit()
    conn.close()
    return jsonify({"message": "User registered successfully"})

# ---------------- ADD REVIEW ----------------
@app.route("/review", methods=["POST"])
def add_review():
    data = request.json
    sentiment = analyze_sentiment(data["review"])

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO reviews (user_id, movie_id, review_text, sentiment)
        VALUES (?, ?, ?, ?)
    """, (
        data["user_id"],
        data["movie_id"],
        data["review"],
        sentiment
    ))

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Review added",
        "sentiment": sentiment
    })

# ---------------- RECOMMEND MOVIES ----------------
@app.route("/recommend/<int:user_id>")
def recommend(user_id):
    movies = recommend_movies(user_id)
    return jsonify(movies)

# ---------------- ADD TO WATCHLIST ----------------
@app.route("/watchlist", methods=["POST"])
def add_watchlist():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO watchlist (user_id, movie_id) VALUES (?, ?)",
        (data["user_id"], data["movie_id"])
    )

    conn.commit()
    conn.close()
    return jsonify({"message": "Added to watchlist"})

# ---------------- RUN SERVER ----------------
if __name__ == "__main__":
    app.run(debug=True)
