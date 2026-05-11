import math

def area_rectangulo(base: float, altura: float) -> float:
    """Calcula el área de un rectángulo."""
    return base * altura

def area_circulo(radio: float) -> float:
    """Calcula el área de un círculo."""
    return math.pi * (radio ** 2)

def area_triangulo(base: float, altura: float) -> float:
    """Calcula el área de un triángulo."""
    return (base * altura) / 2
