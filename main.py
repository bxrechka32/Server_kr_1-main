from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import field_validator
import re

from models import User, UserAge, Feedback

app = FastAPI()

# ---------- Задание 1.2 ----------
@app.get("/")
def html_page():
    return FileResponse("index.html")

# ---------- Задание 1.3 ----------
@app.post("/calculate")
def calculate(num1: int, num2: int):
    return {"result": num1 + num2}

# ---------- Задание 1.4 ----------
user = User(
    name="Ваше Имя и Фамилия",
    id=1
)

@app.get("/users")
def get_user():
    return user

# ---------- Задание 1.5 ----------
@app.post("/user")
def create_user(user: UserAge):
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": user.age >= 18
    }

# ---------- Задания 2.1 – 2.2 --------
feedbacks = []
FORBIDDEN_WORDS = ["кринж", "рофл", "вайб"]

@field_validator("message", mode="before")
def check_forbidden_words(value: str):
    for word in FORBIDDEN_WORDS:
        if re.search(word, value, re.IGNORECASE):
            raise ValueError("Использование недопустимых слов")
    return value

@app.post("/feedback")
def create_feedback(feedback: Feedback):
    feedbacks.append(feedback)
    return {
        "message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."
    }
