import random

# Обучающие данные (вопрос → ответ)
data = [
    ("привет", "Привет!"),
    ("как дела", "У меня всё отлично!"),
    ("как тебя зовут", "Я мини-нейронка 🤖"),
    ("пока", "До встречи!"),
]

# Простая "модель" — хранит веса (случайно сначала)
weights = {}

# Функция обучения
def train():
    for question, answer in data:
        for word in question.split():
            if word not in weights:
                weights[word] = answer

# Функция ответа
def predict(user_input):
    words = user_input.lower().split()
    
    for word in words:
        if word in weights:
            return weights[word]
    
    return random.choice([
        "Не понял 🤔",
        "Скажи иначе",
        "Интересно..."
    ])

# Обучаем модель
train()

# Чат в консоли
print("Мини-нейронка запущена! Напиши 'выход' чтобы выйти.\n")

while True:
    user_input = input("Ты: ")
    
    if user_input.lower() == "выход":
        break
    
    response = predict(user_input)
    print("Бот:", response)