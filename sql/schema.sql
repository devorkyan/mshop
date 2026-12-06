-- Удаляем все существующие таблицы для избегания конфликтов
DROP TABLE IF EXISTS cart_items CASCADE;
DROP TABLE IF EXISTS carts CASCADE;
DROP TABLE IF EXISTS laptops CASCADE;
DROP TABLE IF EXISTS smartphones CASCADE;
DROP TABLE IF EXISTS users CASCADE;

-- Таблица для хранения информации о пользователях
CREATE TABLE users (
    id            BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    email         VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    full_name     VARCHAR(100) NOT NULL,
    role          VARCHAR(20)  NOT NULL DEFAULT 'user'
                  CHECK (role IN ('user', 'admin')),
    created_at    TIMESTAMPTZ  NOT NULL DEFAULT now()
);

-- Таблица для хранения информации о смартфонах
CREATE TABLE smartphones (
    id            BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    brand         VARCHAR(50)   NOT NULL,
    model         VARCHAR(100)  NOT NULL,
    price         NUMERIC(10,2) NOT NULL CHECK (price > 0),
    stock         INTEGER       NOT NULL DEFAULT 0 CHECK (stock >= 0),
    os            VARCHAR(30)   NOT NULL,
    ram_gb        SMALLINT      NOT NULL CHECK (ram_gb > 0),
    storage_gb    INTEGER       NOT NULL CHECK (storage_gb > 0),
    screen_inches NUMERIC(3,1)  NOT NULL CHECK (screen_inches > 0),
    color         VARCHAR(30),
    created_at    TIMESTAMPTZ   NOT NULL DEFAULT now()
);

-- Таблица для хранения информации о ноутбуках
CREATE TABLE laptops (
    id            BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    brand         VARCHAR(50)   NOT NULL,
    model         VARCHAR(100)  NOT NULL,
    price         NUMERIC(10,2) NOT NULL CHECK (price > 0),
    stock         INTEGER       NOT NULL DEFAULT 0 CHECK (stock >= 0),
    cpu           VARCHAR(100)  NOT NULL,
    gpu           VARCHAR(100),
    ram_gb        SMALLINT      NOT NULL CHECK (ram_gb > 0),
    storage_gb    INTEGER       NOT NULL CHECK (storage_gb > 0),
    screen_inches NUMERIC(3,1)  NOT NULL CHECK (screen_inches > 0),
    created_at    TIMESTAMPTZ   NOT NULL DEFAULT now()
);

-- Таблица для хранения корзины пользователя
CREATE TABLE carts (
    id         BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id    BIGINT      NOT NULL UNIQUE REFERENCES users (id) ON DELETE CASCADE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Таблица для хранения информации о предметах в корзине пользователя
CREATE TABLE cart_items (
    id            BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    cart_id       BIGINT   NOT NULL REFERENCES carts (id) ON DELETE CASCADE,
    smartphone_id BIGINT   REFERENCES smartphones (id) ON DELETE RESTRICT,
    laptop_id     BIGINT   REFERENCES laptops (id) ON DELETE RESTRICT,
    quantity      INTEGER  NOT NULL DEFAULT 1 CHECK (quantity > 0),

    CONSTRAINT cart_items_one_product CHECK (
        (smartphone_id IS NOT NULL)::int + (laptop_id IS NOT NULL)::int = 1
    )
);

-- Индекс уникальности предметов в корзине
CREATE UNIQUE INDEX uq_cart_smartphone ON cart_items (cart_id, smartphone_id)
    WHERE smartphone_id IS NOT NULL;
CREATE UNIQUE INDEX uq_cart_laptop ON cart_items (cart_id, laptop_id)
    WHERE laptop_id IS NOT NULL;