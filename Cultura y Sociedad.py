def calcular_promedio(numeros):
    """Calcula el promedio de una lista de números.

    Args:
        numeros (list[float]): Lista de valores numéricos.

    Returns:
        float: Promedio aritmético de la lista.

    Raises:
        ValueError: Si la lista está vacía.
    """
    if not numeros:
        raise ValueError("La lista no puede estar vacía.")
    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    notas = [8, 9, 7, 9]
    print(f"Promedio: {calcular_promedio(notas):.2f}")
