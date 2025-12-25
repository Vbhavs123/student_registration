
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DATABASE = 'students.db'



def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn



def init_db():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            gender TEXT NOT NULL,
            course TEXT NOT NULL,
            agree INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()


init_db()



@app.route('/')
def index():
    conn = get_db()
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()
    return render_template('index.html', students=students)



@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        data = (
            request.form['name'],
            request.form['email'],
            request.form['gender'],
            request.form['course'],
            1 if 'agree' in request.form else 0
        )

        conn = get_db()
        conn.execute(
            "INSERT INTO students (name, email, gender, course, agree) VALUES (?, ?, ?, ?, ?)",
            data
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    return render_template('add_student.html')


@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):
    conn = get_db()

    if request.method == 'POST':
        data = (
            request.form['name'],
            request.form['email'],
            request.form['gender'],
            request.form['course'],
            1 if 'agree' in request.form else 0,
            id
        )

        conn.execute("""
            UPDATE students
            SET name=?, email=?, gender=?, course=?, agree=?
            WHERE id=?  
        """, data)
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    student = conn.execute(
        "SELECT * FROM students WHERE id=?", (id,)
    ).fetchone()
    conn.close()

    return render_template('edit_student.html', student=student)



@app.route('/delete/<int:id>')
def delete_student(id):
    conn = get_db()
    conn.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
