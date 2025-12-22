# Flask Boilerplate

## 1. Project Overview

This project is a **minimal task management web app** built with Flask. You can add tasks, mark them complete, and delete them.

The goal is to be **small, readable, and easy to experiment with** so you can focus on learning how a Flask app is put together: routes, templates, database models, and forms.

---

## 2. Learning Goals

By working with this repo you will:

- Understand a basic **Flask app structure**.
- Write and read **routes and view functions**.
- Use **templates** and **static files** (CSS/JS) with `url_for`.
- Work with a database via a **SQLAlchemy model** (`Task`).
- Handle **forms**, **POST requests**, and **CSRF protection**.
- Read and implement **TODO / CHALLENGE** comments in the code.
- Practice extending a small codebase in safe, testable steps.

---

## 3. Tech Stack

- **Python 3.14+** – programming language.
- **Flask** – web framework (routing, requests, responses).
- **Flask-SQLAlchemy** – ORM and database integration.
- **Flask-WTF** – CSRF protection and form helpers.
- **python-dotenv** – loads environment variables from `.env`.
- **Gunicorn** – production WSGI server (for deployment later).

---

## 4. Project Structure

High-level layout:

```text
tasks/
├── app.py                # Flask app, routes, app factory / setup
├── models.py             # SQLAlchemy models (Task)
├── pyproject.toml        # Project metadata and dependencies
├── templates/
│   ├── base.html         # Base layout (extended by other templates)
│   ├── index.html        # Task list UI (home page)
│   └── hello.html        # Simple template demo with variables
└── static/
    ├── js/
    │   └── script.js     # Main client-side JS (loaded via url_for)
```

Key pieces:

- **`app.py`**
  - Creates the Flask app.
  - Configures the database and CSRF protection.
  - Defines routes like `/`, `/add`, `/complete/<id>`, `/delete/<id>`, `/hello/...`, `/sum/...`.
- **`models.py`**
  - Defines the `Task` model:
    - `id: int` primary key.
    - `title: str` (max length 42).
    - `completed: bool`.
  - Uses `Flask-SQLAlchemy` to connect to the database.
- **`templates/`**
  - `base.html`: shared HTML layout (head, CSS/JS includes, blocks).
  - `index.html`: extends `base.html`, shows the task list and forms.
  - `hello.html`: shows how to pass variables into templates.
- **`static/`**
  - JavaScript files loaded via `url_for('static', filename='js/script.js')`.
- **`pyproject.toml`**
  - Defines the package name and dependencies (Flask, Flask-SQLAlchemy, etc.).
  - Used by tools like `pip` or `uv` to install dependencies.

---

## 5. Getting Started

### Prerequisites

- **Python 3.14+**
- **pip** (or `uv`).

### 5.1. Clone the repository

```bash
git clone https://github.com/camiloll/flask-boilerplate.git
cd flask-boilerplate
```

### 5.2. Create and activate a virtual environment

If using `uv` skip to next step.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

*(To deactivate later: `deactivate`.)*

### 5.3. Install dependencies

Using `uv`:
```bash
uv sync
```

Using `pip`:
```bash
pip install -r requirements.txt
```

Use whichever matches your setup.

### 5.4. Create a `.env` file

Create a `.env` file in the project root (same folder as `app.py`):

```bash
cat > .env << 'EOF'
DATABASE_URL=sqlite:///tasks.db
SECRET_KEY=change-me-in-production
EOF
```

- `DATABASE_URL` – SQLAlchemy database URI.
  - `sqlite:///tasks.db` creates a SQLite file named `tasks.db` in this folder.
- `SECRET_KEY` – used for sessions and CSRF protection.
  - For development, any random string is fine.

---

## 6. Running the App

Make sure your virtual environment is active (`source .venv/bin/activate`).

### Option 1: Run with `python app.py`

```bash
python app.py
```

### Option 2: Run with `flask run`

```bash
flask run -p 3000 --debug
```

Now open:

- `http://127.0.0.1:3000/` or
- `http://localhost:3000/`

To stop the server:

- Press **Ctrl+C** in the terminal.

---

## 7. Using the App

### Main UI (`/`)

Open `/` in your browser to see the task list.

You can:

- **Add a task**
  - Use the form at the top of the page.
  - Enter a short title (max length 42 characters).
  - Submit the form to create a new `Task` row in the database.
- **Mark a task complete / incomplete**
  - Click the provided button or checkbox (depending on UI).
  - This sends a `POST` to `/complete/<id>` and toggles the `completed` flag.
- **Delete a task**
  - Use the delete button next to a task.
  - This sends a `POST` to `/delete/<id>` and removes it from the database.

### CSRF protection

Forms in the templates include:

```html
{{ csrf_token() }}
```

This adds a hidden input with a **CSRF token**. It:

- Helps protect against cross-site request forgery attacks.
- Requires `SECRET_KEY` to be set in `.env`.
- Must be included in every POST form so Flask-WTF can validate it.

### Other example routes

- **`GET /hello/<name>`**
  - Renders `hello.html` with the provided `name` variable.
  - Shows how to pass data from a view function to a template.
- **`POST /hello/form`**
  - Handles form data submitted from a page.
- **`POST /hello/json` and `/hello/jsonify`**
  - Show how to accept JSON and return JSON or plain text responses.
- **`GET|POST /sum/<a>/<b>`**
  - Converts the URL segments to integers and returns their sum.
  - Demonstrates path parameters and type conversion.

---

## 8. Code Tour

### 8.1. The `Task` model (`models.py`)

Conceptually:

```python
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(42), nullable=False)
    completed = db.Column(db.Boolean, default=False)
```

- `Task` maps to a database table.
- Each instance is a row with `id`, `title`, and `completed`.
- You’ll see it used in `app.py` for queries like:
  - `Task.query.all()` – list tasks.
  - `Task(title=...)` + `db.session.add(...)` – create a task.
  - `db.session.commit()` – save changes.

### 8.2. Database initialization

In `app.py` you’ll see something like:

```python
from models import db

# ... create app ...

db.init_app(app)

with app.app_context():
    db.create_all()
```

- `db.init_app(app)` connects SQLAlchemy to the Flask app.
- `app.app_context()` sets up context so Flask knows which app is active.
- `db.create_all()` creates tables for all models if they don’t exist.

### 8.3. Templates and `base.html`

`index.html` typically starts with:

```jinja2
{% extends "base.html" %}

{% block content %}
  <!-- page content -->
{% endblock %}
```

- `base.html` defines the overall HTML skeleton and named blocks (like `content`).
- Child templates override these blocks.
- Static JS is included using:

```jinja2
<script src="{{ url_for('static', filename='js/script.js') }}"></script>
```

This lets Flask manage URLs and caching.

---

## 9. Extending the Project (Exercises / Challenges)

Use the CHALLENGE comments in the code as a guide. Here are some suggested extensions:

### 9.1. Database fields

- Add `created_at` and `updated_at` timestamp columns to `Task`.
  - Automatically set `created_at` on insert.
  - Update `updated_at` on every change.

### 9.2. New routes and actions

Add routes (and buttons in the UI) to:

- **Toggle all tasks** complete/incomplete.
- **Delete all tasks**.
- **Delete only completed tasks**.

Think about:

- What HTTP method to use (usually `POST` for actions).
- How to reflect the changes in the template after redirect.

### 9.3. Improve math routes

- Extend `/sum/<a>/<b>` to:
  - Support floats (`1.5`, `-2.3`).
  - Handle negative numbers safely.
  - Return helpful error messages for invalid input.
- Add a `/divide/<a>/<b>` route:
  - Parse inputs as numbers.
  - Handle divide-by-zero by returning a friendly error.
  - Consider status codes (e.g., 400 for bad requests).

As you add features:

- Keep routes small and focused.
- Update templates to match new behavior.
- Keep your changes readable for future you (and your teammates).

---

## 10. Troubleshooting / FAQ

**Q: I get a database connection error.**

- Check that `.env` exists and contains a valid `DATABASE_URL`.
- For SQLite, confirm the folder is writable:
  - `DATABASE_URL=sqlite:///tasks.db` should create `tasks.db` in the project root.
- If you renamed the project folder, make sure your working directory is correct.

---

**Q: I get a CSRF token error when submitting a form.**

- Ensure `SECRET_KEY` is set in `.env` and that the app is loading it.
- Check that your form template includes `{{ csrf_token() }}` inside the `<form>` tag.
- If you changed form method/URL, ensure the view uses CSRF-protected form handling.

---

**Q: Nothing happens when I run `python app.py`.**

- Ensure your virtual environment is active:
  - `source .venv/bin/activate`
- Make sure you are in the correct directory (where `app.py` lives).
- Look for error messages in the terminal:
  - Syntax errors or import errors will prevent the server from starting.
- If using `flask run`, confirm `FLASK_APP=app` is set accordingly.

---

**Q: My changes don’t show up in the browser.**

- Make sure the server restarted (if not in debug mode).
- When changing the db models make sure to update the database or to install a [migrations extension](http://flask-migrate.readthedocs.io/en/latest/).
- Check that you edited the correct template (e.g., `templates/index.html`).
- Force-refresh the browser.

---

## 11. Next Steps

Once you’re comfortable with this app, you can:

- Add **user authentication** (sign up, log in, log out).
- Add more fields to `Task`:
  - Description, priority, due date, tags, etc.
- Switch to a different database:
  - e.g., PostgreSQL with `DATABASE_URL=postgresql://...`.
- Deploy the app:
  - Use **Gunicorn** as the WSGI server.
  - Deploy to a simple hosting provider (PythonAnywhere, Render, Railway, etc.).
- Add tests for your routes and models.

Use this project as a sandbox for trying ideas in Flask, SQLAlchemy, and web development in general.
