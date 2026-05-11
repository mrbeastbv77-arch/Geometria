import math

def volumen_paralelepipedo(largo: float, ancho: float, alto: float) -> float:
    """Calcula el volumen de un paralelepípedo (caja rectangular)."""
    return largo * ancho * alto

def volumen_cono(radio: float, altura: float) -> float:
    """Calcula el volumen de un cono."""
    return (math.pi * (radio ** 2) * altura) / 3

def volumen_esfera(radio: float) -> float:
    """Calcula el volumen de una esfera."""
    return (4 / 3) * math.pi * (radio ** 3)
