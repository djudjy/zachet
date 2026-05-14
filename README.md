# Минимальный сайт мероприятий (Django + MySQL)

Функции:
- регистрация и вход;
- личный кабинет и аватар;
- создание мероприятий;
- просмотр мероприятий;
- комментарии;
- оценка мероприятий (1-5).

## Быстрый запуск

1. Установить зависимости:
```bash
pip install -r requirements.txt
```

2. Создать БД в MySQL, например `eventhub_db`.

3. Настроить переменные окружения:
```bash
export MYSQL_DATABASE=eventhub_db
export MYSQL_USER=root
export MYSQL_PASSWORD=your_password
export MYSQL_HOST=127.0.0.1
export MYSQL_PORT=3306
```

4. Применить миграции:
```bash
python manage.py makemigrations
python manage.py migrate
```

5. Создать администратора:
```bash
python manage.py createsuperuser
```

6. Запустить сервер:
```bash
python manage.py runserver
```

Сайт: `http://127.0.0.1:8000/`

