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


# ==========================================
# Summary (for the top cards)
# ==========================================

@app.route("/api/summary")
def summary():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:

        cursor.execute(
            "SELECT COUNT(*) AS total_posts, SUM(likes) AS total_likes, "
            "SUM(comments) AS total_comments, SUM(shares) AS total_shares FROM posts"
        )
        totals = cursor.fetchone()

        cursor.execute(
            "SELECT platform, MAX(followers_count) AS followers FROM accounts GROUP BY platform"
        )
        followers = cursor.fetchall()

        return jsonify({"totals": totals, "followers": followers})

    except mysql.connector.Error as e:

        print("Summary Fetch Error :", e)

        return jsonify({"error": "Could not load summary"}), 500

    finally:

        cursor.close()
        conn.close()


# ==========================================
# Posts
# ==========================================

@app.route("/api/posts", methods=["GET"])
def get_posts():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:

        cursor.execute("SELECT * FROM posts ORDER BY post_date DESC")

        return jsonify(cursor.fetchall())

    except mysql.connector.Error as e:

        print("Fetch Posts Error :", e)

        return jsonify({"error": "Could not load posts"}), 500

    finally:

        cursor.close()
        conn.close()


@app.route("/api/posts", methods=["POST"])
def add_post():

    data = request.get_json()

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute(
            "INSERT INTO posts (platform, caption, likes, comments, shares, post_date) "
            "VALUES (%s, %s, %s, %s, %s, %s)",
            (
                data["platform"],
                data["caption"],
                data["likes"],
                data["comments"],
                data["shares"],
                data["post_date"]
            )
        )

        conn.commit()

        return jsonify({"message": "Post added successfully"}), 201

    except mysql.connector.Error as e:

        conn.rollback()

        print("Add Post Error :", e)

        return jsonify({"error": "Could not add post"}), 500

    finally:

        cursor.close()
        conn.close()


@app.route("/api/posts/<int:post_id>", methods=["DELETE"])
def delete_post(post_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("DELETE FROM posts WHERE id = %s", (post_id,))

        conn.commit()

        return jsonify({"message": "Post deleted"})

    except mysql.connector.Error as e:

        conn.rollback()

        print("Delete Post Error :", e)

        return jsonify({"error": "Could not delete post"}), 500

    finally:

        cursor.close()
        conn.close()


# ==========================================
# Follower Growth (for the chart)
# ==========================================

@app.route("/api/accounts", methods=["GET"])
def get_accounts():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:

        cursor.execute("SELECT * FROM accounts ORDER BY recorded_date ASC")

        return jsonify(cursor.fetchall())

    except mysql.connector.Error as e:

        print("Fetch Accounts Error :", e)

        return jsonify({"error": "Could not load accounts"}), 500

    finally:

        cursor.close()
        conn.close()


@app.route("/api/accounts", methods=["POST"])
def add_account():

    data = request.get_json()

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute(
            "INSERT INTO accounts (platform, followers_count, recorded_date) VALUES (%s, %s, %s)",
            (data["platform"], data["followers_count"], data["recorded_date"])
        )

        conn.commit()

        return jsonify({"message": "Account record added"}), 201

    except mysql.connector.Error as e:

        conn.rollback()

        print("Add Account Error :", e)

        return jsonify({"error": "Could not add account"}), 500

    finally:

        cursor.close()
        conn.close()


if __name__ == "__main__":

    app.run(debug=True, port=5000)
