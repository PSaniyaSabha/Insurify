from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Function to connect DB
def get_db():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# Create table (runs once)
def create_table():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS policies (
            number TEXT PRIMARY KEY,
            name TEXT,
            type TEXT,
            premium INTEGER
        )
    ''')
    conn.close()

create_table()

# 🏠 Home - View
@app.route('/')
def index():
    conn = get_db()
    policies = conn.execute("SELECT * FROM policies").fetchall()
    conn.close()
    return render_template('index.html', policies=policies)

# ➕ Add
@app.route('/add', methods=['GET', 'POST'])
def add_policy():
    if request.method == 'POST':
        conn = get_db()
        conn.execute(
            "INSERT INTO policies VALUES (?, ?, ?, ?)",
            (
                request.form['number'],
                request.form['name'],
                request.form['type'],
                request.form['premium']
            )
        )
        conn.commit()
        conn.close()
        return redirect('/')
    return render_template('add.html')

# ❌ Delete
@app.route('/delete/<number>')
def delete_policy(number):
    conn = get_db()
    conn.execute("DELETE FROM policies WHERE number=?", (number,))
    conn.commit()
    conn.close()
    return redirect('/')

# ✏️ Update
@app.route('/update/<number>', methods=['GET', 'POST'])
def update_policy(number):
    conn = get_db()

    if request.method == 'POST':
        conn.execute(
            "UPDATE policies SET name=?, type=?, premium=? WHERE number=?",
            (
                request.form['name'],
                request.form['type'],
                request.form['premium'],
                number
            )
        )
        conn.commit()
        conn.close()
        return redirect('/')

    policy = conn.execute(
        "SELECT * FROM policies WHERE number=?", (number,)
    ).fetchone()
    conn.close()

    return render_template('update.html', policy=policy)


if __name__ == '__main__':
    app.run(debug=True)