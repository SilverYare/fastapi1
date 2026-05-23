from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from pydantic import ValidationError
from models import User, UserWithAge, Feedback, ValidatedFeedback

# Хранилище для отзывов (Задания 2.1 и 2.2)
feedbacks_list = []

# Создаём экземпляр приложения (можно переименовать переменную)
my_fastapi_app = FastAPI(title="FastAPI Контрольная работа", version="1.0")


# ==================== Задание 1.1 ====================
@my_fastapi_app.get("/")
async def root():
    return {"message": "Авторелоад действительно работает"}


# ==================== Задание 1.2 ====================
@my_fastapi_app.get("/page")
async def get_html_page():
    return FileResponse("index.html")


# ==================== Задание 1.3* ====================
@my_fastapi_app.post("/calculate")
async def calculate(num1: int, num2: int):
    return {"sum": num1 + num2}


# ==================== Задание 1.4 ====================
# Создаём экземпляр пользователя
my_user = User(name="Ваше Имя и Фамилия", id=1)


@my_fastapi_app.get("/users")
async def get_user():
    return my_user


# ==================== Задание 1.5* ====================
@my_fastapi_app.post("/user")
async def check_user_age(user: UserWithAge):
    is_adult = user.age >= 18
    return {"name": user.name, "age": user.age, "is_adult": is_adult}


# ==================== Задание 2.1 ====================
@my_fastapi_app.post("/feedback")
async def submit_feedback(feedback: Feedback):
    # Сохраняем отзыв в список
    feedbacks_list.append(feedback.dict())
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}


# ==================== Задание 2.2* ====================
@my_fastapi_app.post("/feedback/validated")
async def submit_validated_feedback(feedback: ValidatedFeedback):
    try:
        # Валидация происходит автоматически через Pydantic
        feedbacks_list.append(feedback.dict())
        return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}
    except ValidationError as e:
        raise HTTPException(status_code=422, detail=e.errors())


# Эндпоинт для просмотра всех отзывов (дополнительный, для удобства проверки)
@my_fastapi_app.get("/feedbacks")
async def get_all_feedbacks():
    return {"feedbacks": feedbacks_list, "count": len(feedbacks_list)}