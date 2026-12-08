def esBinario(strbinario):
    """
    Comprueba si una cadena de texto representa un número binario válido.
    Devuelve True si solo contiene '0' y '1', o False en caso contrario.
    """
    # Comprobamos primero que el dato recibido sea realmente una cadena de texto (str).
    # Si nos pasan un número (1001), None o una lista (["1", "0"]), devolvemos False.
    if not isinstance(strbinario, str):
        return False

    # Comprobamos si la cadena está vacía
    if len(strbinario) == 0:
        return False

    # Recorremos cada carácter para asegurarnos de que solo sean '0' o '1'
    for digit in strbinario:
        if digit not in ["0", "1"]:
            return False

    return True


def binarioADecimal(strbinario):
    """
    Convierte una cadena de texto binaria (base 2) a un número entero decimal (base 10).
    """
    # La función int() con un segundo parámetro '2' interpreta el texto como base binaria
    return int(strbinario, 2)

# En este bloque nos aseguramos que el código siguiente solo se ejecute si abrimos este archivo directamente,
# y NO cuando se importe desde otro archivo
if __name__ == '__main__':
    # Pedimos el dato al usuario por teclado; input() siempre lo guarda como texto (string)
    strbinario = input("Introduce un número binario: ")

    # Llamamos a nuestra función para validar si lo que escribió es realmente binario
    if esBinario(strbinario):
        # Si es válido, llamamos a la segunda función para calcular su valor decimal
        decimal = binarioADecimal(strbinario)
        # Mostramos el resultado usando una f-string para insertar las variables en el texto
        print(f"El número binario {strbinario} en decimal es: {decimal}")
    else:
        # Si esBinario() devolvió False, avisamos al usuario sin que el programa se rompa
        print("Error: El valor introducido no es un número binario válido.")