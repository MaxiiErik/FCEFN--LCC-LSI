#Errores en un programa
    #print(a) #NameError: name 'a' is not defined

    #print(3 +'abc') #TypeError: unsupported operand type(s) for +: 'int' and 'str'

    #print(2/0) #ZeroDivisionError: division by zero

    #lista=[5,7,11,21]
    #for i in range(15): print(lista[i]) #IndexError: list index out of range

#Python provee un manejo muy completo de las excepciones, que incluye las instrucciones:
    #o assert: para probar si una afirmación es verdadera o falsa.
    #o raise: para forzar el lanzamiento de una excepción.
    #o try-except-else-finally: bloque para manejar y capturar excepciones, y determinar qué hacer cuando sea capturada una excepción

"""#EJEMPLO ASSERT
def calcularArea(base, altura):
    # Usamos assert para verificar que la base y la altura sean positivas
    assert base > 0, "La base debe ser mayor que 0"
    assert altura > 0, "La altura debe ser mayor que 0"
    
    # Si las aserciones son verdaderas, se calcula el área
    area = base * altura
    return area

if __name__ == '__main__':
# Prueba 1: base y altura positivas
    print(calcularArea(5, 3))  # Salida esperada: 15
# Prueba 2: base negativa
# Esta línea causará una AssertionError porque la base es negativa
    print(calcularArea(-5, 3))  # AssertionError: La base debe ser mayor que 0"""

"""#EJEMPLO RAISE
# Función que calcula el área de un rectángulo
def calcularArea(base, altura):
    # Verificamos que la base sea positiva
    if base <= 0:
        raise ValueError
    # Verificamos que la altura sea positiva
    if altura <= 0:
        raise ValueError
    # Si las condiciones se cumplen, calculamos el área
    area = base * altura
    return area

if __name__ == '__main__':
    # Caso de prueba 1: base y altura positivas
    try:
        print(calcularArea(5, 3))  # Salida esperada: 15
    except ValueError:
        print("Error de valor")
    # Caso de prueba 2: base negativa
    try:
        print(calcularArea(-5, 3))
    except ValueError:
        print("La base y la altura debe ser mayor que 0")  # Salida esperada: La base y la altura debe ser mayor que 0
    # Caso de prueba 3: altura negativa
    try:
        print(calcularArea(5, -3))
    except ValueError:
        print("La base y la altura debe ser mayor que 0")  # Salida esperada: La base y la altura debe ser mayor que 0"""

""" #EJEMPLO try-except-else-finally
 # Función que calcula el área de un rectángulo
def calcularArea(base, altura):
    # Verificamos que la base sea positiva
    if base <= 0:
        raise ValueError("La base debe ser mayor que 0")
    # Verificamos que la altura sea positiva
    if altura <= 0:
        raise ValueError("La altura debe ser mayor que 0")
    # Si las condiciones se cumplen, calculamos el área
    area = base * altura
    return area

if __name__ == '__main__':
    #Prueba 1
    try:
        # Intentamos calcular el área con valores válidos
        resultado = calcularArea(5, 3)
    except ValueError as e:
        # Capturamos y manejamos cualquier ValueError que se lance
        print(f"Error: {e}")
    else:
        # Si no se lanza ninguna excepción, se ejecuta el bloque else
        print(f"El área del rectángulo es: {resultado}")
    finally:
        # Este bloque siempre se ejecuta, independientemente de si hubo excepción o no
        print("Finalizando el cálculo del área.")

    # Prueba 2
    try:
        # Intentamos calcular el área con una base negativa
        resultado = calcularArea(-5, 3)
    except ValueError as e:
        # Capturamos y manejamos cualquier ValueError que se lance
        print(f"Error: {e}")
    else:
        # Si no se lanza ninguna excepción, se ejecuta el bloque else
        print(f"El área del rectángulo es: {resultado}")
    finally:
        # Este bloque siempre se ejecuta, independientemente de si hubo excepción o no
        print("Finalizando el cálculo del área.")

    #Prueba 3
    try:
        # Intentamos calcular el área con una altura negativa
        resultado = calcularArea(5, -3)
    except ValueError as e:
        # Capturamos y manejamos cualquier ValueError que se lance
        print(f"Error: {e}")
    else:
        # Si no se lanza ninguna excepción, se ejecuta el bloque else
        print(f"El área del rectángulo es: {resultado}")
    finally:
        # Este bloque siempre se ejecuta, independientemente de si hubo excepción o no
        print("Finalizando el cálculo del área.")"""


"""# Definimos una nueva excepción personalizada
class ErrordeArea(Exception):
    __dimension: float
    __mensaje: str
    def __init__(self, dimension, mensaje="Area inválida"):
        self.__dimension = dimension
        self.__dimensionmensaje = mensaje
        super().__init__(f"{mensaje}: {dimension}")

# Función que calcula el área de un rectángulo
def calcularArea(base, altura):
    # Verificamos que la base sea positiva
    if base <= 0:
        raise ErrordeArea(base, "La base debe ser mayor que 0")
    
    # Verificamos que la altura sea positiva
    if altura <= 0:
        raise ErrordeArea(altura, "La altura debe ser mayor que 0")
    
    # Si las condiciones se cumplen, calculamos el área
    area = base * altura
    return area
if __name__ == '__main__':
    # Prueba 1
    resultado = calcularArea(5, 3)
    print(f"El área del rectángulo es: {resultado}")

    # Prueba 2
    resultado = calcularArea(-5, 3)
    print(f"El área del rectángulo es: {resultado}")
"""