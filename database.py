import psycopg2
from psycopg2 import sql
import os

class Database:
    def __init__(self):
        self.connection = None
        self.connect()
    
    def connect(self):
        try:
            self.connection = psycopg2.connect(
                host="localhost",
                database="proyecto_BD",
                user="proyecto",
                password="Gab09-6930053",  # Cambia por tu password
                port="5432"
            )
            print("✅ Conexión a PostgreSQL exitosa")
        except Exception as e:
            print(f"❌ Error conectando a PostgreSQL: {e}")
    
    def get_connection(self):
        if self.connection is None or self.connection.closed:
            self.connect()
        return self.connection
    
    def close(self):
        if self.connection:
            self.connection.close()

# Instancia global
db = Database()