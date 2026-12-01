-- Заполнение таблицы смартфонов
INSERT INTO smartphones (brand, model, price, stock, os, ram_gb, storage_gb, screen_inches, color) VALUES
    ('Apple',   'iPhone 15',      799.00, 25, 'iOS',     6, 128, 6.1, 'Black'),
    ('Apple',   'iPhone 15 Pro', 1099.00, 15, 'iOS',     8, 256, 6.1, 'Titanium'),
    ('Samsung', 'Galaxy S24',     849.00, 30, 'Android', 8, 256, 6.2, 'Violet'),
    ('Xiaomi',  'Redmi Note 13',  249.00, 60, 'Android', 8, 128, 6.6, 'Blue'),
    ('Google',  'Pixel 8',        699.00, 10, 'Android', 8, 128, 6.2, 'Obsidian');

-- Заполнение таблицы ноутбуков
INSERT INTO laptops (brand, model, price, stock, cpu, gpu, ram_gb, storage_gb, screen_inches) VALUES
    ('Apple',  'MacBook Air 13 M3',  1099.00, 20, 'Apple M3',        'Integrated',    8,  256, 13.6),
    ('Apple',  'MacBook Pro 14 M3',  1599.00, 12, 'Apple M3 Pro',    'Integrated',   18,  512, 14.2),
    ('Lenovo', 'ThinkPad E14',        899.00, 18, 'Intel Core i5',   'Integrated',   16,  512, 14.0),
    ('ASUS',   'ROG Strix G16',      1499.00,  7, 'Intel Core i7',   'RTX 4060',     16, 1024, 16.0),
    ('HP',     'Pavilion 15',         649.00, 25, 'AMD Ryzen 5',     'Integrated',   16,  512, 15.6);