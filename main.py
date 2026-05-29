import sqlite3
from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)
app.secret_key = "super_secret_key"


def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn



db = get_db_connection()

db.execute('''
CREATE TABLE IF NOT EXISTS comment_cats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    comment TEXT NOT NULL,
    created_at TEXT NOT NULL
)
''')

db.execute('''
CREATE TABLE IF NOT EXISTS comment_dogs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    comment TEXT NOT NULL,
    created_at TEXT NOT NULL
)
''')

db.execute('''
CREATE TABLE IF NOT EXISTS comment_snakes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    comment TEXT NOT NULL,
    created_at TEXT NOT NULL
)
''')

db.commit()
db.close()



@app.route('/', methods=['GET', 'POST'])
def cats():
    if request.method == 'POST':
        name = request.form['name']
        comment = request.form['comment']
        created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        db = get_db_connection()
        db.execute(
            'INSERT INTO comment_cats (name, comment, created_at) VALUES (?, ?, ?)',
            (name, comment, created_at)
        )
        db.commit()
        db.close()

        return redirect(url_for('cats'))

    db = get_db_connection()
    comments = db.execute(
        'SELECT * FROM comment_cats ORDER BY id DESC'
    ).fetchall()
    db.close()

    return render_template('index.html', comments=comments)



@app.route('/dogs', methods=['GET', 'POST'])
def dogs():
    if request.method == 'POST':
        name = request.form['name']
        comment = request.form['comment']
        created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        db = get_db_connection()
        db.execute(
            'INSERT INTO comment_dogs (name, comment, created_at) VALUES (?, ?, ?)',
            (name, comment, created_at)
        )
        db.commit()
        db.close()

        return redirect(url_for('dogs'))

    db = get_db_connection()
    comments = db.execute(
        'SELECT * FROM comment_dogs ORDER BY id DESC'
    ).fetchall()
    db.close()

    return render_template('dogs.html', comments=comments)



@app.route('/snakes', methods=['GET', 'POST'])
def snakes():
    if request.method == 'POST':
        name = request.form['name']
        comment = request.form['comment']
        created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        db = get_db_connection()
        db.execute(
            'INSERT INTO comment_snakes (name, comment, created_at) VALUES (?, ?, ?)',
            (name, comment, created_at)
        )
        db.commit()
        db.close()

        return redirect(url_for('snakes'))

    db = get_db_connection()
    comments = db.execute(
        'SELECT * FROM comment_snakes ORDER BY id DESC'
    ).fetchall()
    db.close()

    return render_template('snakes.html', comments=comments)


if __name__ == '__main__':
    app.run(debug=True)