# 3) README.md
# Telegram Новый Год Бот
Бот генерирует новогодние предсказания с помощью бесплатных моделей HuggingFace.


## Установка
1. Получите токен Telegram от @BotFather.
2. Получите HuggingFace Access Token.
3. Загрузите проект на Render или Replit.
4. Добавьте переменные окружения:
- BOT_TOKEN
- HF_TOKEN
5. Установите зависимости:
```
pip install -r requirements.txt
```
6. Запустите бот:
```
python app.py
```


---


# Инструкция для Render
1. Создайте новый Web Service.
2. Подключите репозиторий GitHub.
3. Runtime: Python 3.
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `python app.py`
6. Добавьте Environment Variables BOT_TOKEN и HF_TOKEN.
7. Нажмите Deploy.
8. Проверяйте работу бота через Telegram.