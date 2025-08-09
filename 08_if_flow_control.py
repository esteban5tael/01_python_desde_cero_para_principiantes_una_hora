# Este archivo muestra cómo usar estructuras de control de flujo if/elif/else en Python
# Autor: Juan Esteban (JEBC-DeV), Medellín, Colombia
# Cada línea está comentada para explicar su propósito y lógica
# Las estructuras de control permiten ejecutar diferentes bloques de código según condiciones

# Se define una variable score (puntuación) para evaluar diferentes casos
# Nota: Solo el último valor asignado será el que se use en la evaluación
score = 97  # Primera asignación (será sobrescrita)
score = 50  # Segunda asignación (será sobrescrita)
score = 5   # Valor final que se usará en la evaluación

# Estructura if/elif/else para evaluar la puntuación
if(score >= 95):
    # Se ejecuta si la puntuación es 95 o mayor
    print(f"¡Excelente trabajo! Tu puntuación de {score} es sobresaliente.")
elif(score >= 50):
    # Se ejecuta si la puntuación está entre 50 y 94
    print(f"¡Buen trabajo! Tu puntuación de {score} es satisfactoria.")
else:
    # Se ejecuta si la puntuación es menor a 50
    print(f"Necesitas mejorar. Tu puntuación de {score} está por debajo del mínimo.")

# Esta línea se ejecuta siempre, independientemente de la condición anterior
print("Fuera de la evaluación: El programa continúa después del bloque if.")