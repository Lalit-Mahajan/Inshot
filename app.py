import os
import re
import sqlite3
from flask import Flask, render_template, request, redirect, session, flash
from sector_data import SECTOR_CATEGORIES

app = Flask(__name__)

# 🔥 CHANGE 1: secret key from ENV
app.secret_key = os.environ.get("SECRET_KEY", "dev_fallback_key")

# ---------------- SQLite helper ----------------
def get_db():
    conn = sqlite3.connect("users.db")
    conn.row_factory = sqlite3.Row
    return conn

# 🔥 CHANGE 2: auto DB init for Render
def init_db():
    if not os.path.exists("users.db"):
        conn = sqlite3.connect("users.db")
        cur = conn.cursor()

        cur.execute("""
          CREATE TABLE IF NOT EXISTS logins(
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              username TEXT,
              password TEXT
          )
        """)

        users = [
            ("Hetavi Shah","HS@18jun07"),
            ("Aryan Hiremath","AH@14jun05"),
            ("Nutan Mahajan","NM@01jun07"),
            ("Isba Patel","IP@12may05"),
            ("Kunal Mahajan","KM@17jun07"),
            ("Gunjan Deore","GD@31oct06"),
            ("Devyani Mahajan","DM@29may08"),
            ("Mudit Verma","MV@10feb03"),
            ("Mansi Patil","MP@19jun07"),
            ("Suryansh Choudhary","SC@26feb95"),
            ("Abhishek Gupta","AG@10may00"),
            ("Lalit Mahajan","LM@29nov01"),
            ("Vedanti Ingle","VI@20sep00"),
            ("Avinash Gupta","AG@12dec99")
        ]

        cur.executemany(
            "INSERT INTO logins(username,password) VALUES (?,?)", users
        )

        conn.commit()
        conn.close()

# 🔥 CALL IT ON STARTUP
init_db()

# ---------------- Slugify ----------------
def slugify(text):
    text = text.lower()
    text = re.sub(r"\(.*?\)", "", text)
    text = text.replace("&", "and")
    text = text.replace("-", " ")
    text = re.sub(r"[^a-z0-9\s]", "", text)
    text = re.sub(r"\s+", "_", text)
    return text.strip("_")

INFO_IMAGES = [
    "i1.jpeg","i2.jpeg","i3.jpeg","i4.jpeg","i5.jpeg",
    "i6.jpeg","i7.jpeg","i8.jpeg","i9.jpeg","i10.jpeg","i11.jpeg"
]

# ---------------- Login ----------------
@app.route("/", methods=["GET","POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        db = get_db()
        cur = db.cursor()
        cur.execute(
            "SELECT * FROM logins WHERE username=? AND password=?",
            (username, password)
        )
        user = cur.fetchone()
        db.close()

        if user:
            session['logged_in'] = True
            return render_template("pop.html", categories=SECTOR_CATEGORIES)
        else:
            flash("Invalid credentials")

    return render_template("login.html")

# ---------------- Home ----------------
@app.route("/home")
def home():
    if not session.get('logged_in'):
        return redirect('/')

    return render_template(
        "home.html",
        categories=SECTOR_CATEGORIES,
        images=INFO_IMAGES
    )

# ---------------- Sector ----------------
@app.route("/sector/<sector_name>")
def sector(sector_name):
    if not session.get('logged_in'):
        return redirect('/')

    folder = slugify(sector_name)
    img_path = os.path.join("static","sector_images", folder)
    images = []

    if os.path.exists(img_path):
        images = [
            img for img in os.listdir(img_path)
            if img.lower().endswith(('.png','.jpg','.jpeg','.webp'))
        ]

    return render_template(
        "sector.html",
        categories=SECTOR_CATEGORIES,
        selected_sector=sector_name,
        images=images,
        folder=folder
    )

# ---------------- Logout ----------------
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)
