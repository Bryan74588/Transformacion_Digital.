# Calcular el promedio de una lista de números

def calcular_promedio(numeros):
    """Calcula el promedio de una lista de números."""
    if len(numeros) == 0:
        return 0

    promedio = sum(numeros) / len(numeros)

    return promedio


calificaciones = [8, 9, 10, 7, 9]

resultado = calcular_promedio(calificaciones)

print("El promedio es:", resultado)
