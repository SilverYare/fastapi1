# Задание 1.3 - POST /calculate
curl -X POST "http://localhost:8000/calculate?num1=10&num2=20"

# Задание 1.5 - POST /user
curl -X POST "http://localhost:8000/user" -H "Content-Type: application/json" -d '{"name": "Иван Петров", "age": 25}'

# Задание 2.1 - POST /feedback
curl -X POST "http://localhost:8000/feedback" -H "Content-Type: application/json" -d '{"name": "Rustam", "message": "Отличный день! Мне нравится ходить в университет!"}'

# Задание 2.2 - POST /feedback/validated (корректный)
curl -X POST "http://localhost:8000/feedback/validated" -H "Content-Type: application/json" -d '{"name": "Артур", "message": "Это тяжело, но я справлюсь!"}'

# Задание 2.2 - POST /feedback/validated (некорректный - запрещённое слово)
curl -X POST "http://localhost:8000/feedback/validated" -H "Content-Type: application/json" -d '{"name": "Артур", "message": "Какой-то кринк у вас тут происходит..."}'

