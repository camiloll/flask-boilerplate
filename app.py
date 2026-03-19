import os

from dotenv import load_dotenv
from flask import Flask, jsonify, redirect, render_template, request, Response
from flask_wtf.csrf import CSRFProtect
from flask_migrate import Migrate
from flask_login import LoginManager

from models import Task, db

app = Flask(__name__)

load_dotenv()  # use environment variables from .env file
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

# Initialize CSRF protection
csrf = CSRFProtect(app)

# Initialize the database
db.init_app(app)

# Initialize migrate
migrate = Migrate(app, db)

login_manager = LoginManager()

login_manager.init_app(app)

# Create the database tables if they don't exist yet
with app.app_context():
    db.create_all()


# Define routes
@app.route("/")
def index():
    # Fetch all tasks from the database
    tasks = Task.query.all()
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add():
    task = Task(title=request.form["title"])
    db.session.add(task)  # Add the new task to the session
    db.session.commit()  # Commit the session to save the task
    response = Response(status=303)
    response.headers["Location"] = "/"
    return response


@app.route("/complete/<int:id>", methods=["POST"])
def complete(id: int):
    # CHALLENGE: if id = -1 toggle all tasks as completed/not completed
    # Also, add proper UI to use this feature
    task = Task.query.get_or_404(id)
    task.completed = not task.completed  # Toggle the completed status
    db.session.commit()
    return redirect("/")


@app.route("/delete/<id>", methods=["POST"])
def delete(id: str):
    # CHALLENGE: if id = -1 delete all tasks
    # Also, add proper UI to use this feature
    
    if id == "-1":
        Task.query.delete()
        db.session.commit()
    else:
        task = Task.query.get_or_404(id)
        db.session.delete(task)  # Delete the task from the session
        db.session.commit()
    return redirect("/")


# CHALLENGE: create a route /delete_completed that deletes all completed tasks
# Also, add proper UI to use this feature

# Example routes demonstrating various features


@app.route("/hello/<string:name>")
def hello(name: str):
    # Render a template with a variable
    return render_template("hello.html", name=name)


@app.route("/hello/form", methods=["POST"])
def hello_form():
    data = request.form
    name = data["name"]  # form data is a dictionary-like object
    return f"Hello {name}"


@app.route("/hello/json", methods=["POST"])
def hello_json():
    data = request.get_json()
    name = data["name"]
    return f"Hello {name}"  # plain text response, not common for APIs


@app.route("/hello/jsonify", methods=["POST"])
def hello_jsonify():
    data = request.get_json()
    name = data["name"]
    # returning a dictionary is automatically converted to JSON
    return jsonify(
        {"message": f"Hello {name}"}
    )  # explicit conversion to JSON using jsonify


@app.route("/sum/<int(signed=True):a>/<int:b>", methods=["GET", "POST"])
def sum(a: int, b: int):
    # CHALLENGE: accept floats as well, signed or unsigned. Example: /sum/3/-2.1 -> 0.9
    return f"Result: {a+b}"


# CHALLENGE: create a route /divide/<a>/<b> that returns a/b, handling division by zero gracefully.


# Run the app using command: python app.py
# Alternatively, you can use: flask run -p 3000 --debug
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=3000, debug=True)
