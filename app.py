
import os
import sqlite3
import threading
import subprocess
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "worksphere-secret-key"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database", "worksphere.db")


def get_db():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                category TEXT NOT NULL,
                priority TEXT NOT NULL DEFAULT 'Medium',
                status TEXT NOT NULL DEFAULT 'Pending',
                due_date TEXT,
                created_at TEXT NOT NULL
            )
        """)


@app.route("/")
def dashboard():
    search = request.args.get("search", "").strip()
    status_filter = request.args.get("status", "All")

    with get_db() as db:
        stats = {
            "total": db.execute(
                "SELECT COUNT(*) FROM tasks"
            ).fetchone()[0],
            "pending": db.execute(
                "SELECT COUNT(*) FROM tasks WHERE status='Pending'"
            ).fetchone()[0],
            "progress": db.execute(
                "SELECT COUNT(*) FROM tasks WHERE status='In Progress'"
            ).fetchone()[0],
            "completed": db.execute(
                "SELECT COUNT(*) FROM tasks WHERE status='Completed'"
            ).fetchone()[0]
        }

        query = "SELECT * FROM tasks WHERE 1=1"
        params = []

        if search:
            query += " AND (title LIKE ? OR category LIKE ?)"
            params.extend([f"%{search}%", f"%{search}%"])

        if status_filter in ["Pending", "In Progress", "Completed"]:
            query += " AND status=?"
            params.append(status_filter)

        query += " ORDER BY id DESC"

        tasks = db.execute(query, params).fetchall()

    return render_template(
        "index.html",
        stats=stats,
        tasks=tasks,
        search=search,
        status_filter=status_filter
    )


@app.route("/add", methods=["GET", "POST"])
def add_task():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        category = request.form.get("category", "").strip()
        priority = request.form.get("priority", "Medium")
        status = request.form.get("status", "Pending")
        due_date = request.form.get("due_date", "")

        if not title or not category:
            flash("Task title and category are required.", "error")
            return redirect(url_for("add_task"))

        if priority not in ["Low", "Medium", "High"]:
            priority = "Medium"

        if status not in ["Pending", "In Progress", "Completed"]:
            status = "Pending"

        with get_db() as db:
            db.execute("""
                INSERT INTO tasks
                (title, description, category, priority, status, due_date, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                title,
                description,
                category,
                priority,
                status,
                due_date,
                datetime.now().strftime("%Y-%m-%d %H:%M")
            ))

        flash("Task created successfully!", "success")
        return redirect(url_for("dashboard"))

    return render_template("add_task.html")


@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):
    with get_db() as db:
        task = db.execute(
            "SELECT * FROM tasks WHERE id=?",
            (task_id,)
        ).fetchone()

        if task is None:
            flash("Task not found.", "error")
            return redirect(url_for("dashboard"))

        if request.method == "POST":
            title = request.form.get("title", "").strip()
            category = request.form.get("category", "").strip()
            priority = request.form.get("priority", "Medium")
            status = request.form.get("status", "Pending")

            if not title or not category:
                flash("Task title and category are required.", "error")
                return redirect(url_for("edit_task", task_id=task_id))

            if priority not in ["Low", "Medium", "High"]:
                priority = "Medium"

            if status not in ["Pending", "In Progress", "Completed"]:
                status = "Pending"

            db.execute("""
                UPDATE tasks
                SET title=?, description=?, category=?, priority=?,
                    status=?, due_date=?
                WHERE id=?
            """, (
                title,
                request.form.get("description", "").strip(),
                category,
                priority,
                status,
                request.form.get("due_date", ""),
                task_id
            ))

            flash("Task updated successfully!", "success")
            return redirect(url_for("dashboard"))

    return render_template("edit_task.html", task=task)


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    with get_db() as db:
        db.execute("DELETE FROM tasks WHERE id=?", (task_id,))

    flash("Task deleted successfully.", "success")
    return redirect(url_for("dashboard"))


def open_browser():
    try:
        subprocess.Popen(
            "start chrome http://127.0.0.1:5000",
            shell=True
        )
    except Exception:
        pass


if __name__ == "__main__":
    init_db()
    threading.Timer(1.5, open_browser).start()
    app.run(debug=False, use_reloader=False)
