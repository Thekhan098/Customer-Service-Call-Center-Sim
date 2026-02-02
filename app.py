from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from functools import wraps

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Required for session management

# ------------------ DATABASE CONNECTION ------------------
def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

# ------------------ LOGIN REQUIRED DECORATOR ------------------
def login_required(f):
    @wraps(f)
    def wrap(*args, **kwargs):
        if "user_id" in session:
            return f(*args, **kwargs)
        else:
            return redirect(url_for("login"))
    return wrap

# ------------------ HOME ------------------
@app.route("/")
def home():
    if "user_id" in session:
        return redirect(url_for("dashboard"))
    else:
        return redirect(url_for("login"))

# ------------------ LOGIN ------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        db = get_db()
        user = db.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        ).fetchone()
        db.close()

        if user:
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            return redirect(url_for("dashboard"))
        else:
            return render_template("login.html", error="Invalid username or password")
    return render_template("login.html")

# ------------------ SIGN-UP ------------------
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        db = get_db()
        try:
            db.execute(
                "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                (username, email, password)
            )
            db.commit()
            db.close()
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            db.close()
            return render_template("signup.html", error="Username already exists")

    return render_template("signup.html")

# ------------------ LOGOUT ------------------
@app.route("/logout")
@login_required
def logout():
    session.clear()
    return redirect(url_for("login"))

# ------------------ DASHBOARD ------------------
@app.route("/dashboard")
@login_required
def dashboard():
    db = get_db()
    normal = db.execute("SELECT COUNT(*) FROM calls WHERE priority='Normal' AND status='Queue'").fetchone()[0]
    emergency = db.execute("SELECT COUNT(*) FROM calls WHERE priority='Emergency' AND status='Queue'").fetchone()[0]
    attended = db.execute("SELECT COUNT(*) FROM calls WHERE status='Attended'").fetchone()[0]
    db.close()
    return render_template("dashboard.html", normal=normal, emergency=emergency, attended=attended, active_page="dashboard")

# ------------------ ADD CALL ------------------
@app.route("/add_call", methods=["GET", "POST"])
@login_required
def add_call():
    if request.method == "POST":
        name = request.form["name"]
        issue = request.form["issue"]
        priority = request.form["priority"]

        db = get_db()
        db.execute(
            "INSERT INTO calls (name, issue, priority, status) VALUES (?, ?, ?, ?)",
            (name, issue, priority, "Queue")
        )
        db.commit()
        db.close()
        return redirect(url_for("queue"))

    return render_template("add_call.html", active_page="add_call")

# ------------------ QUEUE ------------------
@app.route("/queue")
@login_required
def queue():
    db = get_db()
    calls = db.execute("SELECT * FROM calls WHERE status='Queue' ORDER BY id ASC").fetchall()
    db.close()
    return render_template("queue.html", calls=calls, active_page="queue")

# ------------------ ATTENDED ------------------
@app.route("/attended")
@login_required
def attended():
    db = get_db()
    calls = db.execute("SELECT * FROM calls WHERE status='Attended' ORDER BY id ASC").fetchall()
    db.close()
    return render_template("attended.html", calls=calls, active_page="attended")

# ------------------ ON HOLD ------------------
@app.route("/on_hold")
@login_required
def on_hold():
    db = get_db()
    calls = db.execute("SELECT * FROM calls WHERE status='On Hold' ORDER BY id ASC").fetchall()
    db.close()
    return render_template("on_hold.html", calls=calls, active_page="on_hold")

# ------------------ HISTORY ------------------
@app.route("/history")
@login_required
def history():
    db = get_db()
    calls = db.execute("SELECT * FROM calls WHERE status='Attended' OR status='Done' ORDER BY id ASC").fetchall()
    db.close()
    return render_template("history.html", calls=calls, active_page="history")

# ------------------ UPDATE CALL STATUS ------------------
@app.route("/update/<int:call_id>/<action>")
@login_required
def update(call_id, action):
    db = get_db()
    if action == "attend":
        db.execute("UPDATE calls SET status='Attended' WHERE id=?", (call_id,))
    elif action == "done":
        db.execute("UPDATE calls SET status='Attended' WHERE id=?", (call_id,))
    elif action == "waiting":
        db.execute("UPDATE calls SET status='On Hold' WHERE id=?", (call_id,))
    db.commit()
    db.close()

    if action == "attend" or action == "waiting":
        return redirect(url_for("queue"))
    elif action == "done":
        return redirect(url_for("attended"))

# ------------------ RUN ------------------
if __name__ == "__main__":
    app.run(debug=True)
