# Constantes para evitar números sin contexto
NOTA_CORTE = 5
NOTA_NOTABLE = 7
NOTA_SOBRESALIENTE = 9

def calcular_media(a, b, c):
    return (a + b + c) / 3

def obtener_calificaciones(media):
    if media >= NOTA_SOBRESALIENTE: 
        return "Sobresaliente"
    if media >= NOTA_NOTABLE:
        return "Notable"
    if media >= NOTA_CORTE:
        return "Aprobado"
    return "Suspenso"

def mostrar(nombre, a, b, c):
    print("Alumno: " + nombre)
    print("Nota 1: " + str(a))
    print("Nota 2: " + str(b))
    print("Nota 3: " + str(c))

    media = calcular_media(a, b, c)
    print("Media: " + str(media))

    print(obtener_calificaciones(media))
    print("----------------------")

def main():
    mostrar("Ana García", 8, 7, 9)
    mostrar("Luis Pérez", 4, 5, 3)
    mostrar("Marta Gómez", 6, 7, 5)

main()