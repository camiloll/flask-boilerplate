from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from datetime import datetime

# Define the base model
class Base(DeclarativeBase):
    pass


# Initialize the database
db = SQLAlchemy(model_class=Base)


# Define the Task model
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(42), nullable=False)
    completed = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, nullable=True, default=datetime.now)
    updated_at = db.Column(db.DateTime, nullable=True, default=datetime.now, onupdate=datetime.now)
    # CHALLENGE: add a created_at, updated_at timestamp columns
    # Also, add proper UI to see this feature in action

    # Optional: define a constructor for type hints
    def __init__(self, title: str, completed: bool = False) -> None:
        super().__init__()
        self.title = title
        self.completed = completed

    # Optional: useful for debugging, try printing Task instances
    def __repr__(self) -> str:
        return f"<Task #{self.id} | {self.title} | {'✔' if self.completed else '✘'}>"
