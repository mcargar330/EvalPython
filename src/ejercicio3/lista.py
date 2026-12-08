def estaEnRango(valor, minimo, maximo):
    """
    Comprueba si 'valor' está comprendido entre 'minimo' y 'maximo' (ambos incluidos).
    Devuelve True si está dentro del rango, o False si está fuera o hay error de tipos.
    """
    # Usamos 'try' por si nos pasan un dato que no sea un número
    try:
        # Comprobamos con 'and' que se cumplan ambas condiciones a la vez
        if valor >= minimo and valor <= maximo:
            return True
        else:
            return False
    # Si intentamos comparar un texto con un número (ej. "hola" >= 1), salta TypeError
    except TypeError:
        return False


def estaEnLista(valor, lista):
    """
    Comprueba si 'valor' se encuentra dentro de 'lista'.
    Devuelve True si existe en la lista, o False en caso contrario.
    """
    # Usamos 'try' por si el segundo parámetro no es una lista, si por ejemplo es un número entero
    try:
        # El operador 'in' busca automáticamente si 'valor' está dentro de 'lista'
        if valor in lista:
            return True
        else:
            return False
    # Si el segundo parámetro no es una colección iterable, capturamos TypeError
    except TypeError:
        return False


# Protegemos el programa principal para que no se ejecute al importar las funciones en los tests
if __name__ == '__main__':
    # Definimos la lista fija de números propuesta en el enunciado del libro
    numeros = [6, 14, 11, 3, 2, 1, 15, 19]

    # Iniciamos 'try' porque la conversión int() fallará si el usuario escribe letras
    try:
        # Pedimos el número por teclado y lo convertimos de texto (str) a entero (int)
        numero = int(input("Introduce un número del 1 al 20: "))

        # Paso 1: Llamamos a estaEnRango() para verificar que esté entre 1 y 20
        if estaEnRango(numero, 1, 20):
            # Paso 2: Si está en rango, llamamos a estaEnLista() para buscarlo en 'numeros'
            if estaEnLista(numero, numeros):
                print(f"¡Correcto! El número {numero} está dentro de la lista.")
            else:
                print(f"El número {numero} está entre 1 y 20, pero NO está en la lista.")
        else:
            # Si estaEnRango() devolvió False, avisamos de que se salió de los límites
            print("Error: El número introducido no está en el rango del 1 al 20.")

    # Si el usuario escribió texto en lugar de un número entero, capturamos ValueError
    except ValueError:
        print("Error: Debes introducir un número entero válido.")