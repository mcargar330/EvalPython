import unittest

# Importamos las 3 funciones
from src.ejercicio2.binario import esBinario
from src.ejercicio3.lista import estaEnRango, estaEnLista


# Creamos una clase de pruebas heredando de unittest.TestCase
class TestFunciones(unittest.TestCase):

    # Test para función esBinario(strbinario)
    def test_esBinario_validos(self):
        # Cadenas binarias correctas -> deben devolver True
        self.assertTrue(esBinario("1001"))
        self.assertTrue(esBinario("0"))
        self.assertTrue(esBinario("1"))
        self.assertTrue(esBinario("00001111"))

    def test_esBinario_invalidos(self):
        # Textos que contienen caracteres distintos de '0' y '1' -> deben devolver False
        self.assertFalse(esBinario("Hola"))
        self.assertFalse(esBinario("1021"))
        self.assertFalse(esBinario("10 01"))
        self.assertFalse(esBinario("-101"))
        self.assertFalse(esBinario("10.1"))

    def test_esBinario_no_deseados(self):
        # Entradas vacías o de tipos incorrectos -> deben devolver False sin lanzar error
        self.assertFalse(esBinario(""))
        self.assertFalse(esBinario(1001))        # Número entero en lugar de string
        self.assertFalse(esBinario(None))
        self.assertFalse(esBinario(["1", "0"]))  # Lista en lugar de string

    # Test para función estaEnRango(valor, minimo, maximo)

    def test_estaEnRango_validos(self):
        # Un valor interior y los dos límites exactos (ambos incluidos)
        self.assertTrue(estaEnRango(10, 1, 20))
        self.assertTrue(estaEnRango(1, 1, 20))   # Límite inferior
        self.assertTrue(estaEnRango(20, 1, 20))  # Límite superior

    def test_estaEnRango_fuera_de_rango(self):
        # Valores justo fuera de los límites y negativos
        self.assertFalse(estaEnRango(0, 1, 20))
        self.assertFalse(estaEnRango(21, 1, 20))
        self.assertFalse(estaEnRango(-5, 1, 20))

    def test_estaEnRango_no_deseados(self):
        # Tipos incompatibles y rangos invertidos
        self.assertFalse(estaEnRango("hola", 1, 20))  # Texto en lugar de número
        self.assertFalse(estaEnRango(None, 1, 20))    # Valor nulo
        self.assertFalse(estaEnRango(5, 20, 1))       # Mínimo mayor que el máximo

    # Test para función estaEnLista(valor, lista)

    def test_estaEnLista_validos(self):
        lista_prueba = [6, 14, 11, 3, 2, 1, 15, 19]
        # Comprobamos un valor intermedio, el primero y el último
        self.assertTrue(estaEnLista(14, lista_prueba))
        self.assertTrue(estaEnLista(6, lista_prueba))
        self.assertTrue(estaEnLista(19, lista_prueba))

    def test_estaEnLista_no_encontrados(self):
        lista_prueba = [6, 14, 11, 3, 2, 1, 15, 19]
        # Valores que no están en la lista
        self.assertFalse(estaEnLista(5, lista_prueba))
        self.assertFalse(estaEnLista(0, lista_prueba))
        self.assertFalse(estaEnLista(-14, lista_prueba))

    def test_estaEnLista_no_deseados(self):
        lista_prueba = [6, 14, 11, 3, 2, 1, 15, 19]
        # Lista vacía y tipos de datos incorrectos
        self.assertFalse(estaEnLista(6, []))            # Lista vacía
        self.assertFalse(estaEnLista("hola", lista_prueba))  # Texto buscado en lista de enteros
        self.assertFalse(estaEnLista(None, lista_prueba))    # Valor nulo
        self.assertFalse(estaEnLista(6, 12345))         # Segundo parámetro no es una lista


if __name__ == '__main__':
    unittest.main()