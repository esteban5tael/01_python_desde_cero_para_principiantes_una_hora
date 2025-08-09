# Este archivo muestra cómo trabajar con listas en Python
# Autor: Juan Esteban (JEBC-DeV), Medellín, Colombia
# Cada línea está comentada para explicar su propósito y lógica
# Las listas son estructuras de datos que permiten almacenar múltiples elementos ordenados

# Se crea una lista con diferentes lenguajes de programación
languages = ["Python", "Java", "JavaScript", "C++", "Ruby"]

# Muestra toda la lista completa
print(f"Lista completa de lenguajes: {languages}")

# Accede al elemento en el índice 1 (segundo elemento, ya que se empieza desde 0)
print(f"Lenguaje en la posición 1 (segundo elemento): {languages[1]}")

# Accede al primer elemento de la lista (índice 0)
print(f"Primer lenguaje de la lista (índice 0): {languages[0]}")

# Esta línea está comentada porque generaría un error al acceder a un índice que no existe
# print(languages[5]) # Esto generará un error de índice

# Modifica el elemento en el índice 1, cambiando "Java" por "TypeScript"
languages[1] = "TypeScript"  # Cambia Java por TypeScript
print(f"Lista después de cambiar Java por TypeScript: {languages}")

# Accede al último elemento usando índice negativo (-1)
print(f"Último lenguaje de la lista (índice -1): {languages[-1]}")

# Accede al tercer elemento desde el final usando índice negativo (-3)
print(f"Tercer lenguaje desde el final (índice -3): {languages[-3]}")

# Obtiene una sublista desde el inicio hasta el índice 3 (no incluido)
print(f"Primeros 3 lenguajes (slice [:3]): {languages[:3]}")

# Obtiene una sublista desde el índice 2 hasta el 3 (no incluido)
print(f"Lenguaje desde índice 2 hasta 3 (slice [2:3]): {languages[2:3]}")

# Obtiene una sublista desde el índice 2 hasta el final
print(f"Lenguajes desde el índice 2 hasta el final (slice [2:]): {languages[2:]}")