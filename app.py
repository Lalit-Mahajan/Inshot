import os
import re
import sqlite3

from flask import Flask,render_template, request, redirect, session, flash
from sector_data import SECTOR_CATEGORIES

app = Flask(__name__)
app.secret_key = "secret123"

# ---------------- SQLite helper ----------------
def get_db():
    conn = sqlite3.connect("users.db")
    conn.row_factory = sqlite3.Row
    return conn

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


# import os
# import re

# from flask import Flask,render_template, request, redirect, session, flash
# from flask_mysqldb import MySQL
# import config
# from sector_data import SECTOR_CATEGORIES
# #import pandas as pd

# app=Flask(__name__)
# app.secret_key="secret123"

# app.config.from_object(config)
# mysql=MySQL(app)

# def slugify(text):
#     text = text.lower()
#     text = re.sub(r"\(.*?\)", "", text)   # remove brackets
#     text = text.replace("&", "and")
#     text = text.replace("-", " ")         # ⭐ IMPORTANT
#     text = re.sub(r"[^a-z0-9\s]", "", text)
#     text = re.sub(r"\s+", "_", text)
#     return text.strip("_")

#     # return text.lower().replace(" ","_")

# INFO_IMAGES=[
#     "i1.jpeg",
#     "i2.jpeg",
#     "i3.jpeg",
#     "i4.jpeg",
#     "i5.jpeg",
#     "i6.jpeg",
#     "i7.jpeg",
#     "i8.jpeg",
#     "i9.jpeg",
#     "i10.jpeg",
#     "i11.jpeg"
# ]


# @app.route("/", methods=["GET","POST"])
# def login():
#     if request.method=="POST":
#         username=request.form["username"]
#         password=request.form["password"]

#         cur=mysql.connection.cursor()
#         cur.execute(
#             "select * from logins where username=%s and password=%s",
#             (username,password)
#         )
#         user=cur.fetchone()
#         cur.close()

#         if user:
#             session['logged_in']=True
#             return render_template("pop.html", categories=SECTOR_CATEGORIES)
#         else:
#             flash("Invalid credentials")
#     return render_template("login.html")        

# @app.route("/home")
# def home():
#     if not session.get('logged_in'):
#         return redirect('/')
#     return render_template(
#         "home.html", 
#         categories=SECTOR_CATEGORIES,
#         images=INFO_IMAGES
#         )

# @app.route("/sector/<sector_name>")
# def sector(sector_name):
#     if not session.get('logged_in'):
#         return redirect('/')

#     folder = slugify(sector_name)
#     img_path=os.path.join("static","sector_images", folder)
#     images=[]

#     if os.path.exists(img_path):
#         #images=os.listdir(img_path)
#         images = [
#         img for img in os.listdir(img_path)
#         if img.lower().endswith(('.png', '.jpg', '.jpeg', '.webp'))
#     ]
#     return render_template(
#         "sector.html", 
#         categories=SECTOR_CATEGORIES, 
#         selected_sector=sector_name,
#         images=images,
#         folder=folder
#         )

# @app.route('/logout')
# def logout():
#     session.clear()
#     return redirect('/')

# if __name__=="__main__":
#     app.run(debug=True)