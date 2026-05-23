from pydantic import BaseModel, Field, field_validator
from typing import List

# Модель для Задания 1.4
class User(BaseModel):
    name: str
    id: int


# Модель для Задания 1.5
class UserWithAge(BaseModel):
    name: str
    age: int


# Модель для Задания 2.1
class Feedback(BaseModel):
    name: str
    message: str


# Модель для Задания 2.2 (с валидацией)
class ValidatedFeedback(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @field_validator('message')
    @classmethod
    def validate_forbidden_words(cls, value: str) -> str:
        forbidden_words = ['кринг', 'рофл', 'вайб']
        # Проверка на наличие запрещённых слов (в любом регистре)
        value_lower = value.lower()
        for word in forbidden_words:
            if word in value_lower:
                raise ValueError('Использование недопустимых слов')
        return value