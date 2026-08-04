from flask import Flask, render_template, request, jsonify
import mysql.connector

app = Flask(__name__)

# ---- EDIT THESE with your own MySQL details ----
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "root",
    "database": "social_dashboard"
}

def get_connection():
    return mysql.connector.connect(**db_config)


@app.route("/")
def home():
    return render_template("index.html")


# ---------- SUMMARY (for the top cards) ----------
@app.route("/api/summary")
def summary():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT COUNT(*) AS total_posts, SUM(likes) AS total_likes, "
                   "SUM(comments) AS total_comments, SUM(shares) AS total_shares FROM posts")
    totals = cursor.fetchone()

    cursor.execute("SELECT platform, MAX(followers_count) AS followers FROM accounts GROUP BY platform")
    followers = cursor.fetchall()

    cursor.close()
    conn.close()
    return jsonify({"totals": totals, "followers": followers})


# ---------- POSTS ----------
@app.route("/api/posts", methods=["GET"])
def get_posts():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM posts ORDER BY post_date DESC")
    posts = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(posts)


@app.route("/api/posts", methods=["POST"])
def add_post():
    data = request.get_json()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO posts (platform, caption, likes, comments, shares, post_date) "
        "VALUES (%s, %s, %s, %s, %s, %s)",
        (data["platform"], data["caption"], data["likes"],
         data["comments"], data["shares"], data["post_date"])
    )
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"message": "Post added successfully"}), 201


@app.route("/api/posts/<int:post_id>", methods=["DELETE"])
def delete_post(post_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM posts WHERE id = %s", (post_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"message": "Post deleted"})


# ---------- FOLLOWER GROWTH (for the chart) ----------
@app.route("/api/accounts", methods=["GET"])
def get_accounts():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM accounts ORDER BY recorded_date ASC")
    accounts = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(accounts)


@app.route("/api/accounts", methods=["POST"])
def add_account():
    data = request.get_json()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO accounts (platform, followers_count, recorded_date) VALUES (%s, %s, %s)",
        (data["platform"], data["followers_count"], data["recorded_date"])
    )
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"message": "Account record added"}), 201


if __name__ == "__main__":
    app.run(debug=True, port=5000)
