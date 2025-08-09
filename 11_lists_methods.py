# Este archivo muestra cómo usar métodos de listas en Python
# Autor: Juan Esteban (JEBC-DeV), Medellín, Colombia
# Cada línea está comentada para explicar su propósito y lógica
# Los métodos de listas permiten realizar operaciones como agregar, eliminar y buscar elementos

# Se crea una lista inicial con diferentes lenguajes de programación
languages = ["Python", "Java", "JavaScript", "C++", "Ruby"]

# Inserta "TypeScript" en la posición 2 (desplaza los elementos hacia la derecha)
languages.insert(2, "TypeScript")
print(f"Después de insertar TypeScript en posición 2: {languages}")

# Inserta "Go" en la posición 0 (al inicio de la lista)
languages.insert(0, "Go")
print(f"Después de insertar Go al inicio (posición 0): {languages}")

# Elimina la primera ocurrencia de "TypeScript" de la lista
languages.remove("TypeScript")
print(f"Después de eliminar TypeScript: {languages}")

# Esta línea está comentada porque generaría un error al intentar eliminar un elemento que no existe
# languages.remove("JaVa") # Esto dará un error porque "JaVa" no está en la lista

# Verifica si "PHP" está presente en la lista usando el operador 'in'
php_exists = "PHP" in languages
print(f"¿'PHP' está en la lista? {php_exists}")

# Obtiene y muestra la cantidad total de elementos en la lista
list_length = len(languages)
print(f"Número total de lenguajes en la lista: {list_length}")

# Elimina todos los elementos de la lista, dejándola vacía
languages.clear()
print(f"Lista después de aplicar clear(): {languages} (lista vacía)")