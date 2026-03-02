"""
Programa: Calcular Calificaciones de Alumnos
Descripción: Calcula la media de tres notas 
por alumno y muestra su calificación (Sobresaliente, Notable, etc.).
Autor: Rafael Ruiz
Fecha: 2 de marzo de 2026
"""

# Constantes para evitar números sin contexto
NOTA_CORTE = 5
NOTA_NOTABLE = 7
NOTA_SOBRESALIENTE = 9

def calcular_media(a, b, c):
    """
    Calcula el promedio aritmético de tres valores numéricos.
    
    Args:
        a, b, c (float): Las tres notas a promediar.
    Returns:
        float: El resultado de la media.
    """
    return (a + b + c) / 3

def obtener_calificaciones(media):
    """
    Determina el rango de calificación basado en una media dada.
    
    Args:
        media (float): El promedio del alumno.
    Returns:
        str: La etiqueta textual de la nota.
    """
    if media >= NOTA_SOBRESALIENTE: 
        return "Sobresaliente"
    if media >= NOTA_NOTABLE:
        return "Notable"
    if media >= NOTA_CORTE:
        return "Aprobado"
    return "Suspenso"

def mostrar(nombre, a, b, c):
    """
    Imprime en consola el reporte detallado del alumno.
    
    Args:
        nombre (str): Nombre completo del alumno.
        a, b, c (int/float): Notas individuales.
    """
    print("Alumno: " + nombre)
    print("Nota 1: " + str(a))
    print("Nota 2: " + str(b))
    print("Nota 3: " + str(c))

    media = calcular_media(a, b, c)
    print("Media: " + str(media))

    # Se evalúa la media para obtener el texto de la calificación final
    print(obtener_calificaciones(media))
    print("----------------------")

def main():
    """
    Punto de entrada principal del programa. 
    Contiene los datos de prueba y coordina las llamadas a mostrar.
    """
    mostrar("Ana García", 8, 7, 9)
    mostrar("Luis Pérez", 4, 5, 3)
    mostrar("Marta Gómez", 6, 7, 5)

main()