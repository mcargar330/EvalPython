# Importamos las 3 funciones desde los paquetes de ejercicio2 y ejercicio3
from src.ejercicio2.binario import esBinario
from src.ejercicio3.lista import estaEnRango, estaEnLista


# Tests con pytest para esBinario(strbinario)

def test_esBinario_validos():
    # Con 'assert', el test pasa si la expresión que le sigue evalúa a True
    assert esBinario("1001") is True
    assert esBinario("0") is True
    assert esBinario("1") is True
    assert esBinario("00001111") is True


def test_esBinario_invalidos():
    # Comprobamos cadenas con caracteres distintos de '0' y '1'
    assert esBinario("Hola") is False
    assert esBinario("1021") is False      # Contiene un '2'
    assert esBinario("10 01") is False     # Contiene un espacio
    assert esBinario("-101") is False      # Contiene un signo negativo
    assert esBinario("10.1") is False      # Contiene un punto decimal


def test_esBinario_no_deseados():
    # Comprobamos entradas vacías y tipos de datos erróneos
    assert esBinario("") is False          # Cadena vacía
    assert esBinario(1001) is False        # Entero en lugar de string
    assert esBinario(None) is False        # Valor nulo
    assert esBinario(["1", "0"]) is False  # Lista en lugar de string


# Tests con pytest para estaEnRango(valor, minimo, maximo)
def test_estaEnRango_validos():

    # Incluimos valores interiores y límites exactos
    assert estaEnRango(10, 1, 20) is True
    assert estaEnRango(1, 1, 20) is True   # Límite inferior
    assert estaEnRango(20, 1, 20) is True  # Límite superior


def test_estaEnRango_fuera_de_rango():
    # Valores fuera de los límites y negativos
    assert estaEnRango(0, 1, 20) is False
    assert estaEnRango(21, 1, 20) is False
    assert estaEnRango(-5, 1, 20) is False


def test_estaEnRango_no_deseados():
    # Tipos incompatibles y rangos invertidos
    assert estaEnRango("hola", 1, 20) is False  # Texto en lugar de número
    assert estaEnRango(None, 1, 20) is False    # Valor nulo
    assert estaEnRango(5, 20, 1) is False       # Mínimo mayor que el máximo


# Test con pytest para estaEnLista(valor, lista)
def test_estaEnLista_validos():
    lista_prueba = [6, 14, 11, 3, 2, 1, 15, 19]
    assert estaEnLista(14, lista_prueba) is True
    assert estaEnLista(6, lista_prueba) is True
    assert estaEnLista(19, lista_prueba) is True


def test_estaEnLista_no_encontrados():
    lista_prueba = [6, 14, 11, 3, 2, 1, 15, 19]
    assert estaEnLista(5, lista_prueba) is False
    assert estaEnLista(0, lista_prueba) is False
    assert estaEnLista(-14, lista_prueba) is False


def test_estaEnLista_no_deseados():
    lista_prueba = [6, 14, 11, 3, 2, 1, 15, 19]
    assert estaEnLista(6, []) is False                 # Lista vacía
    assert estaEnLista("hola", lista_prueba) is False  # Texto en lista de enteros
    assert estaEnLista(None, lista_prueba) is False    # Valor nulo
    assert estaEnLista(6, 12345) is False              # Segundo parámetro no es una lista