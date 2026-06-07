from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Database Setup
def init_db():
    conn = sqlite3.connect('notes.db')
    cur = conn.cursor()

    cur.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT,
            created_at TEXT
        )
    ''')

    conn.commit()
    conn.close()

# Initialize Database
init_db()

# Home Page
@app.route('/')
def index():
    conn = sqlite3.connect('notes.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM notes ORDER BY id DESC")
    notes = cur.fetchall()

    conn.close()

    return render_template('index.html', notes=notes)

# Add Note
@app.route('/add', methods=['POST'])
def add_note():
    content = request.form['content']
    created_at = datetime.now().strftime("%d-%m-%Y %H:%M")

    conn = sqlite3.connect('notes.db')
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO notes (content, created_at) VALUES (?, ?)",
        (content, created_at)
    )

    conn.commit()
    conn.close()

    return redirect('/')

# Delete Note
@app.route('/delete/<int:id>')
def delete_note(id):
    conn = sqlite3.connect('notes.db')
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM notes WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')

# Edit Note
@app.route('/edit/<int:id>', methods=['POST'])
def edit_note(id):
    updated_note = request.form['updated_note']

    conn = sqlite3.connect('notes.db')
    cur = conn.cursor()

    cur.execute(
        "UPDATE notes SET content=? WHERE id=?",
        (updated_note, id)
    )

    conn.commit()
    conn.close()

    return redirect('/')

# Run Application
if __name__ == '__main__':
    app.run(debug=True)