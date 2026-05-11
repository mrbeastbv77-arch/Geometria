from src.geometria.areas import area_rectangulo, area_circulo, area_triangulo
from src.geometria.volumenes import volumen_paralelepipedo, volumen_cono, volumen_esfera

def ejecutar_pruebas():
    print("--- CÁLCULO DE ÁREAS ---")
    base_r = float(input("Ingresa la base del rectángulo: "))
    altura_r = float(input("Ingresa la altura del rectángulo: "))
    print(f"Área del rectángulo: {area_rectangulo(base_r, altura_r):.2f}\n")

    radio_c = float(input("Ingresa el radio del círculo: "))
    print(f"Área del círculo: {area_circulo(radio_c):.2f}\n")

    base_t = float(input("Ingresa la base del triángulo: "))
    altura_t = float(input("Ingresa la altura del triángulo: "))
    print(f"Área del triángulo: {area_triangulo(base_t, altura_t):.2f}\n")

    print("--- CÁLCULO DE VOLÚMENES ---")
    largo_p = float(input("Ingresa el largo del paralelepípedo: "))
    ancho_p = float(input("Ingresa el ancho del paralelepípedo: "))
    alto_p = float(input("Ingresa el alto del paralelepípedo: "))
    print(f"Volumen del paralelepípedo: {volumen_paralelepipedo(largo_p, ancho_p, alto_p):.2f}\n")

    radio_cono = float(input("Ingresa el radio del cono: "))
    altura_cono = float(input("Ingresa la altura del cono: "))
    print(f"Volumen del cono: {volumen_cono(radio_cono, altura_cono):.2f}\n")

    radio_esf = float(input("Ingresa el radio de la esfera: "))
    print(f"Volumen de la esfera: {volumen_esfera(radio_esf):.2f}\n")

if __name__ == "__main__":
    ejecutar_pruebas()
