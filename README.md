# 📊 "Фабрика даних" test task

**Стек**: FastAPI + MySQL 8 + async SQLAlchemy

## 🚀 Швидкий старт

### Вимоги
- Python 3.12+
- Docker & Docker Compose
- 2GB+ вільної ОЗУ

### Встановлення

1. Клонування репозиторію
```bash
git clone https://github.com/b7sj3o/test_task_robomate.git && cd test_task_robomate
```

2. Встановлення pipx - скористайтесь <a href="https://pipx.pypa.io/stable/installation/">цією документацією</a>

3. Встановлення Poetry:
```bash
pipx install poetry
```

4. Встановлення залежностей:
```bash
poetry install
```

### Env файли

Створити `.env`:
```bash
DEBUG=False 
IS_DOCKER=True

DATABASE_URL=mysql+aiomysql://<username>:<password>@localhost:3306/<your_db_name>
DOCKER_DATABASE_URL=mysql+aiomysql://<username>:<password>@db:3306/<your_db_name>

MYSQL_ROOT_PASSWORD=<password> # for mysql image
MYSQL_DATABASE=<your_db_name> # for mysql image

SECRET_KEY=your_secret_key
BATCH_SIZE=2000
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```


## Запуск
```bash
docker compose up
```

Після цього проєкт автоматично:

- розгорне MySQL 8 у контейнері
- підготує таблиці
- один раз завантажить тестові (фейкові) дані
- запустить FastAPI-сервер



## 🔐 Авторизація через JWT

Більшість ендпоїнтів вимагають авторизації за допомогою JWT-токена. Щоб отримати та використовувати токен:

1. **Перейдіть у Swagger**
   
   Відкрийте у браузері: [http://localhost:8000/docs](http://localhost:8000/docs)

2. **Знайдіть ендпоїнт авторизації**

   ```
   POST /auth/token
   ```

3. **Отримайте токен**
   
   - У полі `username` введіть будь-який текст (наприклад, `test_user`)
   - Натисніть "Execute".
   - У відповіді отримаєте об’єкт з токеном:

     ```json
     {
       "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6..."
     }
     ```

   - Скопіюйте значення токена без лапок.

4. **Авторизуйтесь у Swagger**

   - У Swagger UI натисніть кнопку **“Authorize”** у верхньому правому куті.
   - Вставте токен (без лапок).
   - Натисніть “Authorize”.

   Тепер ви зможете викликати захищені ендпоїнти через Swagger.


## 🌐 Доступ до API
```
API: http://localhost:8000
Swagger Docs: http://localhost:8000/docs
```