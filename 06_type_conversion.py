# Este archivo muestra cómo realizar conversiones de tipo en Python
# Autor: Juan Esteban (JEBC-DeV), Medellín, Colombia
# Cada línea está comentada para explicar su propósito y lógica
# Ideal para principiantes que desean aprender a convertir datos entre diferentes tipos

# Solicita al usuario que ingrese su edad (como texto)
user_age = input("Indícame tu edad: \n")

# Convierte la edad ingresada (string) a un número entero
numeric_user_age = int(user_age)

# Imprime la edad del usuario sumándole 2 años, mostrando el resultado como entero
print(f"Tu edad dentro de 2 años será: {numeric_user_age + 2}")

# Convierte la edad a tipo float y la imprime con un mensaje descriptivo
print(f"Tu edad en formato decimal (float) es: {float(numeric_user_age)}")

# Convierte la edad a tipo booleano y explica el resultado
print(f"¿Tu edad como valor booleano? {bool(numeric_user_age)} (True si es distinto de cero)")

# Muestra el valor booleano de False explícitamente
print(f"El valor booleano de False es: {bool(False)}")

# Muestra el valor booleano de None explícitamente
print(f"El valor booleano de None es: {bool(None)}")

# Muestra el valor booleano de 0 explícitamente
print(f"El valor booleano de 0 es: {bool(0)}")