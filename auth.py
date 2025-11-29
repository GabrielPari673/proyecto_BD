from database import db
from fastapi import Request, Response
from fastapi.responses import RedirectResponse
import hashlib

class AuthSystem:
    def __init__(self):
        pass
    
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def authenticate(self, username, password):
        try:
            conn = db.get_connection()
            cursor = conn.cursor()
            
            # Buscar persona por CI
            query = """
            SELECT p.id_persona, p.nombre, p.paterno, p.materno, p.ci,
                   t.id_trabajador, t.tipo, t.turno
            FROM persona p
            LEFT JOIN trabajador t ON p.id_persona = t.id_trabajador
            WHERE p.ci = %s
            """
            
            cursor.execute(query, (username,))
            user_data = cursor.fetchone()
            
            if not user_data:
                return False, "Usuario no encontrado", None
            
            # En sistema real, verificar contraseña hasheada
            # Por ahora, usamos CI como contraseña
            if username != password:
                return False, "Contraseña incorrecta", None
            
            user_info = {
                'id_persona': user_data[0],
                'nombre': user_data[1],
                'paterno': user_data[2],
                'materno': user_data[3],
                'ci': user_data[4],
                'id_trabajador': user_data[5],
                'tipo_trabajador': user_data[6],
                'turno': user_data[7],
                'rol': self.determine_role(user_data[5], user_data[6])
            }
            
            cursor.close()
            return True, "Login exitoso", user_info
            
        except Exception as e:
            return False, f"Error de autenticación: {e}", None
    
    def determine_role(self, id_trabajador, tipo_trabajador):
        if not id_trabajador:
            return "cliente"
        
        try:
            conn = db.get_connection()
            cursor = conn.cursor()
            
            cursor.execute("SELECT 1 FROM cajero WHERE id_cajero = %s", (id_trabajador,))
            if cursor.fetchone():
                return "cajero"
            
            cursor.execute("SELECT 1 FROM cocinero WHERE id_cocinero = %s", (id_trabajador,))
            if cursor.fetchone():
                return "cocinero"
            
            return tipo_trabajador.lower() if tipo_trabajador else "trabajador"
            
        except Exception as e:
            print(f"Error determinando rol: {e}")
            return "trabajador"

auth_system = AuthSystem()