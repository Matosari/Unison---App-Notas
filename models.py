import sqlite3
import os

class Nota:
    def __init__(self, id=None, titulo="", contenido=""):
        self.id = id
        self.titulo = titulo
        self.contenido = contenido
    
    def __repr__(self):
        return f"Nota(id={self.id}, titulo='{self.titulo}', contenido='{self.contenido}')"

class ManejadorDeNotas:
    def __init__(self, db_name="notasBD.db"):
        self.db_name = db_name
        self._crear_tabla_si_no_existe()
    
    def _get_connection(self):
        """Obtiene una conexión a la base de datos"""
        conn = sqlite3.connect(self.db_name)
        conn.execute("PRAGMA foreign_keys = ON")
        return conn
    
    def _crear_tabla_si_no_existe(self):
        """Crea la tabla si no existe"""
        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS notas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    titulo TEXT NOT NULL,
                    contenido TEXT NOT NULL
                )
            ''')
            conn.commit()
        finally:
            conn.close()
    
    def crear_nota(self, nota):
        """Crea una nueva nota en la base de datos"""
        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO notas (titulo, contenido) VALUES (?, ?)",
                (nota.titulo, nota.contenido)
            )
            conn.commit()
            nota.id = cursor.lastrowid
        finally:
            conn.close()
        return nota
    
    def obtener_todas_las_notas(self):
        """Obtiene todas las notas de la base de datos"""
        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT id, titulo, contenido FROM notas ORDER BY id DESC")
            resultados = cursor.fetchall()
        finally:
            conn.close()
            
        notas = []
        for resultado in resultados:
            nota = Nota(id=resultado[0], titulo=resultado[1], contenido=resultado[2])
            notas.append(nota)
        return notas
    
    def obtener_nota_por_id(self, id):
        """Obtiene una nota específica por su ID"""
        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT id, titulo, contenido FROM notas WHERE id = ?", (id,))
            resultado = cursor.fetchone()
        finally:
            conn.close()
            
        if resultado:
            return Nota(id=resultado[0], titulo=resultado[1], contenido=resultado[2])
        return None
    
    def actualizar_nota(self, nota):
        """Actualiza una nota existente"""
        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE notas SET titulo = ?, contenido = ? WHERE id = ?",
                (nota.titulo, nota.contenido, nota.id)
            )
            conn.commit()
            rowcount = cursor.rowcount
        finally:
            conn.close()
        return rowcount > 0
    
    def eliminar_nota(self, id):
        """Elimina una nota por su ID"""
        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM notas WHERE id = ?", (id,))
            conn.commit()
            rowcount = cursor.rowcount
        finally:
            conn.close()
        return rowcount > 0
    
    def limpiar_tabla(self):
        """Limpia todas las notas de la tabla (útil para pruebas)"""
        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM notas")
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='notas'")
            conn.commit()
        finally:
            conn.close()
    
    def contar_notas(self):
        """Cuenta el número total de notas"""
        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM notas")
            count = cursor.fetchone()[0]
        finally:
            conn.close()
        return count
    
    def verificar_estado_bd(self):
        """Método para verificar el estado de la base de datos"""
        conn = self._get_connection()
        try:
            cursor = conn.cursor()
            
            # Verificar tablas
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tablas = cursor.fetchall()
            
            # Contar notas
            cursor.execute("SELECT COUNT(*) FROM notas")
            count = cursor.fetchone()[0]
            
            return {
                'db_name': self.db_name,
                'tablas': [tabla[0] for tabla in tablas],
                'total_notas': count
            }
            
        finally:
            conn.close()