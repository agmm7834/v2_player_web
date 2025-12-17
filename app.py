from flask import Flask, render_template, request, redirect, send_from_directory
import sqlite3, os

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def get_db():
    return sqlite3.connect("database.db")

# DB yaratish
with get_db() as db:
    db.execute("""
        CREATE TABLE IF NOT EXISTS songs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            filename TEXT
        )
    """)

@app.route("/")
def index():
    db = get_db()
    songs = db.execute("SELECT * FROM songs").fetchall()
    return render_template("index.html", songs=songs)

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["song"]
    if file:
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)

        db = get_db()
        db.execute(
            "INSERT INTO songs (title, filename) VALUES (?, ?)",
            (file.filename, file.filename)
        )
        db.commit()
    return redirect("/")

@app.route("/music/<name>")
def music(name):
    return send_from_directory(UPLOAD_FOLDER, name)

if __name__ == "__main__":
    app.run(debug=True)

