# Este archivo muestra cómo usar bucles for en Python
# Autor: Juan Esteban (JEBC-DeV), Medellín, Colombia
# Cada línea está comentada para explicar su propósito y lógica
# Los bucles for permiten iterar sobre secuencias de manera más elegante que while

# Se crea una lista de lenguajes de programación para usar en los ejemplos
languages = ["Python", "Java", "JavaScript", "C++", "Ruby"]

print("=== Ejemplo 1: Recorrer lista usando range() e índices ===")
# Recorre la lista usando range() para obtener índices de 0 hasta len(languages)-1
for language in range(len(languages)):
    print(f"Lenguaje en posición {language}: {languages[language]}")

print("\n=== Ejemplo 2: Recorrer lista directamente (más pythónico) ===")
# Forma más elegante: recorre directamente los elementos de la lista
for language in languages:
    print(f"Procesando lenguaje: {language}")

print("\n=== Ejemplo 3: Recorrer con enumerate() para obtener índice y valor ===")
# enumerate() proporciona tanto el índice como el valor en cada iteración
for index, language in enumerate(languages):
    print(f"Posición {index}: {language}")

print(f"\nTotal de lenguajes procesados: {len(languages)}")