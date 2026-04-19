import sqlite3
import csv

# Создание и подключение к БД
connection = sqlite3.connect('library.db')
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

# Удаление старых таблиц
cursor.execute("DROP TABLE IF EXISTS concert")
cursor.execute("DROP TABLE IF EXISTS musician")
cursor.execute("DROP TABLE IF EXISTS tickets")

# Таблица групп
cursor.execute("""
CREATE TABLE musician (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    genre TEXT NOT NULL,
    age limit TEXT NOT NULL
)
""")
# Таблица продажи билетов
cursor.execute("""
CREATE TABLE tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name of the site TEXT NOT NULL,
    capacity TEXT NOT NULL,
    address TEXT NOT NULL,
    tickets sold TEXT NOT NULL
)
""")
# Таблица концертов
cursor.execute("""
CREATE TABLE concert (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    musician_id INTEGER NOT NULL,
    tickets_id INTEGER NOT NULL,
    start_time TEXT NOT NULL,
    end_time TEXT NOT NULL,
    FOREIGN KEY (musician_id) REFERENCES musician(id),
    FOREIGN KEY (tickets_id) REFERENCES tickets(id)
)
""")
