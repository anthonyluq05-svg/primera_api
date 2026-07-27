import sqlite3
import os

from flask import Flask, render_template, jsonify
from dotenv import load_dotenv

load_dotenv()

DB_URL = os.getenv("DATABASE_URL")

app = Flask(__name__)

def get_db():
    db = sqlite3.connect(DB_URL)
    # db.row_factory = sqlite3.Row
    # sin eso: [(1, '2026-07-25 07:10:04', 'Primer post', 'Que tal pythonistas'), (2, '2026-07-25 07:11:39', 'Segundo post', 'Buen dia con todos')]
    # al usar eso se puede ir directamente a un dato en especifico: {{ posts_list [0][3]}} -> Que tal pythonistas
    return db


@app.route("/posts", methods=["GET"])
def list_posts():
    connection = get_db()
    posts_data = connection.execute("SELECT * FROM posts").fetchall()
    connection.close()
    return render_template("index.html", posts_list=posts_data)

@app.route("/api/posts", methods=['GET'])
def list_posts_json():
    connection = get_db()
    posts_data = connection.execute("SELECT * FROM posts").fetchall()
    connection.close()
    return jsonify(posts_data)