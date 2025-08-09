# Este archivo muestra cómo usar operadores lógicos en Python
# Autor: Juan Esteban (JEBC-DeV), Medellín, Colombia
# Cada línea está comentada para explicar su propósito y lógica
# Los operadores lógicos permiten combinar múltiples condiciones y evaluar expresiones complejas

# Se define una variable de edad para usar en los ejemplos
age = 22

# Evalúa si la edad es mayor a 18 y muestra el resultado
print(f"¿La edad {age} es mayor a 18? {age > 18}")

# Evalúa si la edad está entre 18 y 30 años (inclusivo y exclusivo respectivamente)
print(f"¿La edad {age} está entre 18 y 30 años? {age > 18 and age < 30}")

# Evalúa si la edad es menor a 18 OR mayor a 30 (fuera del rango 18-30)
print(f"¿La edad {age} está fuera del rango 18-30? {age < 18 or age > 30}")

# Muestra el resultado de negar el valor True
print(f"El resultado de 'not True' es: {not True}")

# Muestra el resultado de negar el valor False
print(f"El resultado de 'not False' es: {not False}")

# Niega la expresión completa (age>18) y muestra el resultado
print(f"¿La edad {age} NO es mayor a 18? {not (age > 18)}")