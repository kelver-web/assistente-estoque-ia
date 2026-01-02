import sqlite3 

conn = sqlite3.connect('estoque.db')
cursor = conn.cursor()

cursor.executescript('''
                     CREATE TABLE produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    categoria TEXT NOT NULL,
    preco REAL NOT NULL,
    quantidade INTEGER NOT NULL,
    entradas INTEGER DEFAULT 0,
    saidas INTEGER DEFAULT 0,
    data_cadastro TEXT DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO produtos (nome, categoria, preco, quantidade, entradas, saidas) VALUES
('Teclado Mecânico', 'Periféricos', 350.90, 20, 30, 10),
('Mouse Gamer', 'Periféricos', 199.99, 35, 50, 15),
('Monitor 24"', 'Monitores', 899.90, 12, 15, 3),
('Monitor 27"', 'Monitores', 1299.00, 8, 10, 2),
('Headset Gamer', 'Áudio', 299.90, 25, 40, 15),
('Caixa de Som Bluetooth', 'Áudio', 180.00, 18, 25, 7),
('Webcam HD', 'Acessórios', 220.50, 14, 20, 6),
('Notebook i5', 'Computadores', 4200.00, 6, 8, 2),
('Notebook i7', 'Computadores', 6200.00, 4, 5, 1),
('Mouse Pad Gamer', 'Acessórios', 59.90, 50, 70, 20),
('HD Externo 1TB', 'Armazenamento', 399.99, 10, 15, 5),
('SSD 500GB', 'Armazenamento', 320.00, 22, 30, 8),
('SSD 1TB', 'Armazenamento', 599.00, 15, 20, 5),
('Pendrive 64GB', 'Armazenamento', 49.90, 60, 80, 20),
('Impressora Jato de Tinta', 'Impressoras', 650.00, 7, 10, 3),
('Impressora Laser', 'Impressoras', 1200.00, 5, 6, 1),
('Cadeira Gamer', 'Móveis', 950.00, 9, 12, 3),
('Mesa Escritório', 'Móveis', 780.00, 6, 8, 2),
('Fonte 600W', 'Hardware', 420.00, 14, 20, 6),
('Fonte 750W', 'Hardware', 520.00, 10, 15, 5),
('Placa de Vídeo GTX 1660', 'Hardware', 1800.00, 5, 7, 2),
('Placa de Vídeo RTX 3060', 'Hardware', 3200.00, 4, 5, 1),
('Processador i5', 'Hardware', 1200.00, 8, 10, 2),
('Processador i7', 'Hardware', 1900.00, 6, 8, 2),
('Memória RAM 8GB', 'Hardware', 220.00, 30, 40, 10),
('Memória RAM 16GB', 'Hardware', 390.00, 20, 30, 10),
('Cooler RGB', 'Hardware', 150.00, 25, 35, 10),
('Gabinete Gamer', 'Hardware', 480.00, 12, 18, 6),
('Placa Mãe B450', 'Hardware', 620.00, 10, 15, 5),
('Placa Mãe B550', 'Hardware', 780.00, 8, 12, 4),
('Roteador Wi-Fi', 'Redes', 250.00, 18, 25, 7),
('Switch 8 Portas', 'Redes', 180.00, 14, 20, 6),
('Cabo HDMI', 'Acessórios', 35.00, 100, 120, 20),
('Cabo USB-C', 'Acessórios', 45.00, 80, 100, 20),
('Adaptador USB', 'Acessórios', 25.00, 90, 110, 20),
('Estabilizador', 'Energia', 280.00, 10, 15, 5),
('Nobreak 1200VA', 'Energia', 980.00, 6, 8, 2),
('Scanner', 'Acessórios', 560.00, 5, 7, 2),
('Leitor de Código de Barras', 'Acessórios', 390.00, 8, 10, 2),
('Tablet 10"', 'Tablets', 1500.00, 7, 10, 3),
('Smartphone Básico', 'Celulares', 900.00, 15, 25, 10),
('Smartphone Intermediário', 'Celulares', 1800.00, 10, 15, 5),
('Smartphone Topo de Linha', 'Celulares', 4200.00, 5, 7, 2),
('Carregador USB', 'Acessórios', 60.00, 70, 90, 20),
('Fone de Ouvido', 'Áudio', 120.00, 40, 60, 20),
('Microfone USB', 'Áudio', 350.00, 12, 18, 6),
('Suporte para Monitor', 'Acessórios', 210.00, 10, 15, 5),
('Hub USB', 'Acessórios', 85.00, 30, 45, 15);
                        ''')

conn.commit()
conn.close()