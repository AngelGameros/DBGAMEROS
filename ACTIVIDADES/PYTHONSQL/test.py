import sqlite3

conn = sqlite3.connect("vanny.db")

cursor = conn.cursor()
cursor.execute("""
                CREATE TABLE IF NOT EXISTS clientes(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    telefono TEXT)""")

cursor.execute("""
            INSERT INTO clientes(nombre, telefono)
            VALUES ('Gameros', '664281-7314')""")
conn.close()