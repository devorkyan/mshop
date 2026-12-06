-- Тестовые пользователи
INSERT INTO users (email, password_hash, full_name, role) VALUES
    ('admin@mshop.local', 'be7e4cab35042ba940e6c8042325bdb4$9f5f9de1c17b6b990f5eba696d991eeec5ab7b15c7f4b72b06f928828fa24b23', 'Demo Admin', 'admin'),
    ('user@mshop.local',  '4215c999ee71b3a78b91025eb935723c$6b17bbc629dbb33e17f6a43cff010ad0e7fa9f49a67f72981ec626102a13d6a9', 'Demo User',  'user');

-- Заполнение таблицы смартфонов
INSERT INTO smartphones (brand, model, price, stock, os, ram_gb, storage_gb, screen_inches, color) VALUES
    ('Apple',    'iPhone 15',          74990.00, 25, 'iOS',     6,  128, 6.1, 'Black'),
    ('Apple',    'iPhone 15 Pro',     104990.00, 15, 'iOS',     8,  256, 6.1, 'Natural Titanium'),
    ('Apple',    'iPhone 16 Pro Max', 139990.00,  9, 'iOS',     8,  512, 6.9, 'Desert Titanium'),
    ('Samsung',  'Galaxy S24',         79990.00, 30, 'Android', 8,  256, 6.2, 'Cobalt Violet'),
    ('Samsung',  'Galaxy S24 Ultra',  119990.00, 12, 'Android', 12, 512, 6.8, 'Titanium Gray'),
    ('Xiaomi',   'Redmi Note 13',      21990.00, 60, 'Android', 8,  128, 6.6, 'Ocean Blue'),
    ('Xiaomi',   '14T Pro',            59990.00, 20, 'Android', 12, 512, 6.7, 'Titan Gray'),
    ('Google',   'Pixel 8',            62990.00, 10, 'Android', 8,  128, 6.2, 'Obsidian'),
    ('Google',   'Pixel 9 Pro',        94990.00, 14, 'Android', 16, 256, 6.3, 'Hazel'),
    ('OnePlus',  '12R',                49990.00, 22, 'Android', 16, 256, 6.8, 'Iron Gray');

-- Заполнение таблицы ноутбуков
INSERT INTO laptops (brand, model, price, stock, cpu, gpu, ram_gb, storage_gb, screen_inches) VALUES
    ('Apple',  'MacBook Air 13 M3',     114990.00, 20, 'Apple M3 (8-core CPU)',              'Apple M3 8-core GPU',         8,  256, 13.6),
    ('Apple',  'MacBook Air 15 M3',     139990.00, 14, 'Apple M3 (8-core CPU)',              'Apple M3 10-core GPU',       16,  512, 15.3),
    ('Apple',  'MacBook Pro 14 M3 Pro', 209990.00, 12, 'Apple M3 Pro (11-core CPU)',         'Apple M3 Pro 14-core GPU',   18,  512, 14.2),
    ('Lenovo', 'ThinkPad E14 Gen 5',     84990.00, 18, 'Intel Core i5-1335U',                'Intel Iris Xe Graphics',     16,  512, 14.0),
    ('Lenovo', 'Legion Pro 5 16',       174990.00,  8, 'Intel Core i7-14700HX',              'NVIDIA GeForce RTX 4070',    32, 1024, 16.0),
    ('ASUS',   'ROG Strix G16',         154990.00,  7, 'Intel Core i7-13650HX',              'NVIDIA GeForce RTX 4060',    16, 1024, 16.0),
    ('ASUS',   'Zenbook 14 OLED',       109990.00, 16, 'Intel Core Ultra 7 155H',            'Intel Arc Graphics',         16,  512, 14.0),
    ('HP',     'Pavilion 15',            64990.00, 25, 'AMD Ryzen 5 7530U',                  'AMD Radeon Graphics',        16,  512, 15.6),
    ('HP',     'Victus 16',             119990.00, 11, 'AMD Ryzen 7 8845HS',                 'NVIDIA GeForce RTX 4060',    16,  512, 16.1),
    ('Acer',   'Swift Go 14',            79990.00, 19, 'AMD Ryzen 7 7730U',                  'AMD Radeon Graphics',        16,  512, 14.0);