# Tema 3: Herramientas de programación y desarrollo de aplicaciones
# Práctica 3: Gestión de proyectos de software (CRUD con Pruebas Unitarias)

import json  # Uso de biblioteca estándar para manejo de estructuras de datos
import unittest

class GestorTareas:
    def __init__(self):
        self.tareas = {}

    # Operación: Crear
    def crear_tarea(self, id_tarea, descripcion):
        self.tareas[id_tarea] = {"descripcion": descripcion, "completada": False}
        return True

    # Operación: Editar
    def editar_tarea(self, id_tarea, nueva_descripcion):
        if id_tarea in self.tareas:
            self.tareas[id_tarea]["descripcion"] = nueva_descripcion
            return True
        return False

    # Operación: Marcar como completada
    def marcar_completada(self, id_tarea):
        if id_tarea in self.tareas:
            self.tareas[id_tarea]["completada"] = True
            return True
        return False

    # Operación: Eliminar
    def eliminar_tarea(self, id_tarea):
        if id_tarea in self.tareas:
            del self.tareas[id_tarea]
            return True
        return False

# --- SECCIÓN DE PRUEBAS UNITARIAS (Requisito de la práctica) ---
class TestGestorTareas(unittest.TestCase):
    def setUp(self):
        self.gestor = GestorTareas()

    def test_ciclo_vida_tarea(self):
        # 1. Probar Creación
        self.assertTrue(self.gestor.crear_tarea("1", "Práctica de Fundamentos"))
        
        # 2. Probar Edición
        self.assertTrue(self.gestor.editar_tarea("1", "Práctica 3 de Fundamentos"))
        self.assertEqual(self.gestor.tareas["1"]["descripcion"], "Práctica 3 de Fundamentos")
        
        # 3. Probar Marcado de Completado
        self.assertTrue(self.gestor.marcar_completada("1"))
        self.assertTrue(self.gestor.tareas["1"]["completada"])
        
        # 4. Probar Eliminación
        self.assertTrue(self.gestor.eliminar_tarea("1"))
        self.assertNotIn("1", self.gestor.tareas)

if __name__ == "__main__":
    print("=== PRÁCTICA 3: EJECUTANDO PRUEBAS UNITARIAS DEL PROYECTO ===")
    # Ejecuta el framework de pruebas nativo en la consola
    unittest.main(argv=['first-arg-is-ignored'], exit=False)
