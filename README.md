# MShop API

Учебный REST API интернет-магазина смартфонов и ноутбуков. Написан на FastAPI, данные хранятся в PostgreSQL.

Что умеет:

- отдавать каталог смартфонов и ноутбуков с фильтрами по бренду, цене и характеристикам;
- регистрировать пользователей и пускать их по email и паролю;
- вести корзину: добавлять товары, менять количество, удалять позиции, очищать её;
- разделять права: удалять товары может только администратор.

## Запуск

Понадобится только [Docker](https://docs.docker.com/get-docker/) с Docker Compose.

```bash
git clone https://github.com/<your-username>/mshop.git
cd mshop
docker compose up --build
```

При первом запуске база создаётся сама: таблицы, каталог товаров и два тестовых пользователя. Когда в консоли появится сообщение, что Uvicorn запущен, откройте:

- http://localhost:8000/docs — интерактивная документация (Swagger), в ней можно пробовать запросы прямо в браузере;
- http://localhost:8000/health — проверка, что приложение работает;
- http://localhost:8000/health/db — проверка подключения к базе.

Остановить: `Ctrl+C`, затем `docker compose down`.

Если нужно вернуть базу к исходному состоянию (например, после правки SQL-файлов), удалите том с данными:

```bash
docker compose down -v
docker compose up --build
```

Если порт 8000 или 5432 уже занят, поменяйте левое число в `ports` в `docker-compose.yml` (например, `"8001:8000"`).

## Тестовые пользователи

| Роль          | Email               | Пароль       | ID |
|---------------|---------------------|--------------|----|
| Администратор | `admin@mshop.local` | `admin12345` | 1  |
| Покупатель    | `user@mshop.local`  | `user12345`  | 2  |

Эти данные только для локальной разработки.

## Как устроена авторизация

Авторизация упрощена. Эндпоинт `/auth/login` возвращает токен-заглушку, пока не проверяется. Текущего пользователя приложение определяет по заголовку `X-User-Id`, в котором передаётся ID пользователя из таблицы выше.

Пример:

```bash
curl http://localhost:8000/cart -H "X-User-Id: 2"
```

В Swagger этот заголовок нужно добавлять вручную к каждому запросу корзины и к удалению товаров (костыль).

## Примеры запросов

Список смартфонов Samsung дешевле 100 000:

```bash
curl "http://localhost:8000/smartphones?brand=samsung&max_price=100000"
```

Добавить два смартфона в корзину покупателя:

```bash
curl -X POST http://localhost:8000/cart/items \
  -H "X-User-Id: 2" \
  -H "Content-Type: application/json" \
  -d '{"product_type": "smartphone", "product_id": 1, "quantity": 2}'
```

Удалить смартфон (только администратор):

```bash
curl -X DELETE http://localhost:8000/smartphones/10 -H "X-User-Id: 1"
```

## Эндпоинты

| Метод  | Путь                 | Что делает                                              |
|--------|----------------------|---------------------------------------------------------|
| POST   | `/auth/register`     | регистрация                                             |
| POST   | `/auth/login`        | вход                                                    |
| GET    | `/smartphones`       | список смартфонов (`brand`, `os`, `min_price`, `max_price`) |
| GET    | `/smartphones/{id}`  | один смартфон                                           |
| POST   | `/smartphones`       | добавить смартфон                                       |
| PATCH  | `/smartphones/{id}`  | изменить смартфон                                       |
| DELETE | `/smartphones/{id}`  | удалить смартфон (администратор)                        |
| GET    | `/laptops`           | список ноутбуков (`brand`, `min_ram`, `min_price`, `max_price`) |
| GET    | `/laptops/{id}`      | один ноутбук                                            |
| POST   | `/laptops`           | добавить ноутбук                                        |
| PATCH  | `/laptops/{id}`      | изменить ноутбук                                        |
| DELETE | `/laptops/{id}`      | удалить ноутбук (администратор)                         |
| GET    | `/cart`              | корзина текущего пользователя                           |
| POST   | `/cart/items`        | добавить товар в корзину                                |
| PATCH  | `/cart/items/{id}`   | изменить количество                                     |
| DELETE | `/cart/items/{id}`   | убрать позицию                                          |
| DELETE | `/cart`              | очистить корзину                                        |

Если товар уже есть в корзине, повторное добавление увеличивает его количество. Товар, лежащий в чьей-то корзине, удалить нельзя, API вернёт 409.

## Структура проекта

```
app/
  main.py          создание приложения и подключение роутеров
  config.py        настройки
  database.py      подключение к PostgreSQL
  routers/         HTTP-эндпоинты
  repositories/    SQL-запросы
  schemas/         Pydantic-схемы запросов и ответов
sql/
  schema.sql         таблицы и ограничения
  schema_insert.sql  тестовые пользователи и каталог товаров
tests/
Dockerfile
docker-compose.yml
pyproject.toml
```

Запрос проходит путь `router` → `repository` → база. Роутер проверяет входные данные и права, репозиторий выполняет SQL.

## Запуск без Docker

Нужны Python 3.14+, [uv](https://docs.astral.sh/uv/) и PostgreSQL.

1. Создайте базу и примените SQL-файлы:

   ```bash
   createdb mshop
   psql mshop -f sql/schema.sql
   psql mshop -f sql/schema_insert.sql
   ```

2. Создайте файл `.env` по образцу `.env.example` и укажите свой `DATABASE_URL`.

3. Установите зависимости и запустите сервер:

   ```bash
   uv sync
   uv run uvicorn app.main:app --reload
   ```