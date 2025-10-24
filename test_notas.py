import pytest
import sqlite3
import os
from models import ManejadorDeNotas, Nota

class TestManejadorDeNotas:
    @pytest.fixture
    def manejador_test(self):
        """Fixture que crea un manejador para pruebas con base de datos de test"""
        test_db = "notasTestBD.db"
        # Eliminar la base de datos de prueba si existe
        if os.path.exists(test_db):
            os.remove(test_db)
        
        manejador = ManejadorDeNotas(test_db)
        yield manejador
        
        # Limpiar después de las pruebas
        if os.path.exists(test_db):
            os.remove(test_db)
    
    def _limpiar_tabla(self, manejador):
        """Método auxiliar para limpiar la tabla antes de cada prueba"""
        with sqlite3.connect(manejador.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM notas")
            conn.commit()
    
    def test_crear_tabla_si_no_existe(self, manejador_test):
        """Test que verifica que la tabla se crea correctamente"""
        with sqlite3.connect(manejador_test.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='notas'")
            resultado = cursor.fetchone()
            assert resultado is not None
            assert resultado[0] == 'notas'
    
    def test_crear_nota(self, manejador_test):
        """Test para crear una nueva nota"""
        self._limpiar_tabla(manejador_test)
        
        nota = Nota(titulo="Test título", contenido="Test contenido")
        nota_creada = manejador_test.crear_nota(nota)
        
        assert nota_creada.id is not None
        assert nota_creada.titulo == "Test título"
        assert nota_creada.contenido == "Test contenido"
    
    def test_obtener_todas_las_notas(self, manejador_test):
        """Test para obtener todas las notas"""
        self._limpiar_tabla(manejador_test)
        
        # Crear notas de prueba
        nota1 = Nota(titulo="Nota 1", contenido="Contenido 1")
        nota2 = Nota(titulo="Nota 2", contenido="Contenido 2")
        
        manejador_test.crear_nota(nota1)
        manejador_test.crear_nota(nota2)
        
        notas = manejador_test.obtener_todas_las_notas()
        
        assert len(notas) == 2
        assert notas[0].titulo == "Nota 2"  # Orden DESC
        assert notas[1].titulo == "Nota 1"
    
    def test_obtener_nota_por_id(self, manejador_test):
        """Test para obtener una nota por su ID"""
        self._limpiar_tabla(manejador_test)
        
        nota = Nota(titulo="Nota específica", contenido="Contenido específico")
        nota_creada = manejador_test.crear_nota(nota)
        
        nota_obtenida = manejador_test.obtener_nota_por_id(nota_creada.id)
        
        assert nota_obtenida is not None
        assert nota_obtenida.id == nota_creada.id
        assert nota_obtenida.titulo == "Nota específica"
        assert nota_obtenida.contenido == "Contenido específico"
    
    def test_obtener_nota_por_id_no_existente(self, manejador_test):
        """Test para obtener una nota con ID que no existe"""
        self._limpiar_tabla(manejador_test)
        
        nota = manejador_test.obtener_nota_por_id(999)
        
        assert nota is None
    
    def test_actualizar_nota(self, manejador_test):
        """Test para actualizar una nota existente"""
        self._limpiar_tabla(manejador_test)
        
        # Crear nota
        nota = Nota(titulo="Título original", contenido="Contenido original")
        nota_creada = manejador_test.crear_nota(nota)
        
        # Actualizar nota
        nota_actualizada = Nota(
            id=nota_creada.id, 
            titulo="Título actualizado", 
            contenido="Contenido actualizado"
        )
        resultado = manejador_test.actualizar_nota(nota_actualizada)
        
        assert resultado is True
        
        # Verificar que se actualizó
        nota_verificada = manejador_test.obtener_nota_por_id(nota_creada.id)
        assert nota_verificada.titulo == "Título actualizado"
        assert nota_verificada.contenido == "Contenido actualizado"
    
    def test_actualizar_nota_no_existente(self, manejador_test):
        """Test para actualizar una nota que no existe"""
        self._limpiar_tabla(manejador_test)
        
        nota = Nota(id=999, titulo="No existe", contenido="No existe")
        resultado = manejador_test.actualizar_nota(nota)
        
        assert resultado is False
    
    def test_eliminar_nota(self, manejador_test):
        """Test para eliminar una nota"""
        self._limpiar_tabla(manejador_test)
        
        # Crear nota
        nota = Nota(titulo="Nota a eliminar", contenido="Contenido")
        nota_creada = manejador_test.crear_nota(nota)
        
        # Eliminar nota
        resultado = manejador_test.eliminar_nota(nota_creada.id)
        
        assert resultado is True
        
        # Verificar que se eliminó
        nota_eliminada = manejador_test.obtener_nota_por_id(nota_creada.id)
        assert nota_eliminada is None
    
    def test_eliminar_nota_no_existente(self, manejador_test):
        """Test para eliminar una nota que no existe"""
        self._limpiar_tabla(manejador_test)
        
        resultado = manejador_test.eliminar_nota(999)
        
        assert resultado is False