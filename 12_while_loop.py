# Este archivo muestra cómo usar bucles while en Python
# Autor: Juan Esteban (JEBC-DeV), Medellín, Colombia
# Cada línea está comentada para explicar su propósito y lógica
# Los bucles while permiten repetir código mientras una condición sea verdadera

# Se crea una lista de lenguajes de programación para usar en los ejemplos
languages = ["Python", "Java", "JavaScript", "C++", "Ruby"]

# Primer ejemplo: Bucle while que cuenta del 0 al 5
print("=== Ejemplo 1: Contador del 0 al 5 ===")
i = 0  # Se inicializa el contador en 0
while i <= 5:  # El bucle continúa mientras i sea menor o igual a 5
    print(f"Valor actual del contador: {i}")
    i += 1  # Se incrementa el contador en 1 en cada iteración

print("\n=== Ejemplo 2: Recorrer lista con while ===")
# Segundo ejemplo: Bucle while para recorrer todos los elementos de la lista
i = 0  # Se reinicia el contador en 0
while i < len(languages):  # El bucle continúa mientras i sea menor que la longitud de la lista
    print(f"Lenguaje en posición {i}: {languages[i]}")
    i += 1  # Se incrementa el contador para pasar al siguiente elemento

print(f"\nTotal de lenguajes procesados: {len(languages)}")