from database import db

def create_test_users():
    try:
        conn = db.get_connection()
        cursor = conn.cursor()
        
        # Limpiar datos existentes
        cursor.execute("DELETE FROM registra")
        cursor.execute("DELETE FROM obtiene")
        cursor.execute("DELETE FROM compone")
        cursor.execute("DELETE FROM detalle_pedido")
        cursor.execute("DELETE FROM se_compra")
        cursor.execute("DELETE FROM pedido")
        cursor.execute("DELETE FROM cajero")
        cursor.execute("DELETE FROM cocinero")
        cursor.execute("DELETE FROM trabajador")
        cursor.execute("DELETE FROM cliente")
        cursor.execute("DELETE FROM persona_telefono")
        cursor.execute("DELETE FROM proveedor_telefono")
        cursor.execute("DELETE FROM persona")
        
        # Insertar personas
        personas = [
            (1, 'Juan', 'Pérez', 'Gómez', 'admin123', 'Av. Principal', '123', 'La Paz'),
            (2, 'María', 'López', 'García', 'cajero123', 'Calle Comercio', '456', 'La Paz'),
            (3, 'Carlos', 'Rodríguez', 'Mendoza', 'cocina123', 'Av. Industrial', '789', 'La Paz'),
            (4, 'Ana', 'Martínez', 'Silva', 'cliente123', 'Calle Usuario', '321', 'La Paz'),
        ]
        
        for persona in personas:
            cursor.execute("""
                INSERT INTO persona (id_persona, nombre, paterno, materno, ci, direccion_calle, direccion_numero, direccion_ciudad)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, persona)
        
        # Insertar trabajadores
        trabajadores = [
            (1, 'administrador', 'mañana'),
            (2, 'cajero', 'tarde'),
            (3, 'cocinero', 'noche')
        ]
        
        for trabajador in trabajadores:
            cursor.execute("""
                INSERT INTO trabajador (id_trabajador, tipo, turno)
                VALUES (%s, %s, %s)
            """, trabajador)
        
        # Insertar cliente
        cursor.execute("INSERT INTO cliente (id_cliente) VALUES (4)")
        
        # Asignar roles específicos
        cursor.execute("INSERT INTO cajero (id_cajero) VALUES (2)")
        cursor.execute("INSERT INTO cocinero (id_cocinero) VALUES (3)")
        
        conn.commit()
        print("✅ Usuarios de prueba creados exitosamente")
        print("\n📋 Credenciales de prueba:")
        print("👑 Administrador: admin123 / admin123")
        print("💵 Cajero: cajero123 / cajero123") 
        print("👨‍🍳 Cocinero: cocina123 / cocina123")
        print("👤 Cliente: cliente123 / cliente123")
        
    except Exception as e:
        print(f"❌ Error creando usuarios: {e}")
        conn.rollback()
    finally:
        cursor.close()

if __name__ == "__main__":
    create_test_users()