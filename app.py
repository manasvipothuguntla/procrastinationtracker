from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# ---------------- DB CONNECTION ----------------
def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

# ---------------- INIT DATABASE ----------------
def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            completed INTEGER DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()

# ---------------- HOME PAGE ----------------
@app.route('/')
def home():
    conn = get_db()
    tasks = conn.execute("SELECT * FROM tasks").fetchall()
    conn.close()
    return render_template("home.html", tasks=tasks)

# ---------------- TASK PAGE ----------------
@app.route('/tasks')
def tasks():
    conn = get_db()
    tasks = conn.execute("SELECT * FROM tasks").fetchall()
    conn.close()
    return render_template("tasks.html", tasks=tasks)

# ---------------- ADD TASK ----------------
@app.route('/add', methods=['POST'])
def add():
    title = request.form['title']

    conn = get_db()
    conn.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
    conn.commit()
    conn.close()

    return redirect('/tasks')

# ---------------- TOGGLE COMPLETE ----------------
@app.route('/update/<int:id>')
def update(id):
    conn = get_db()
    conn.execute("UPDATE tasks SET completed = NOT completed WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect('/tasks')

# ---------------- DELETE TASK ----------------
@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db()
    conn.execute("DELETE FROM tasks WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect('/tasks')

# ---------------- ANALYTICS PAGE ----------------
@app.route('/analytics')
def analytics():
    conn = get_db()
    tasks = conn.execute("SELECT * FROM tasks").fetchall()

    done = len([t for t in tasks if t["completed"]])
    pending = len(tasks) - done

    conn.close()

    return render_template("analytics.html", done=done, pending=pending)

# ---------------- RUN APP ----------------
if __name__ == "__main__":
    init_db()
    app.run(debug=True)