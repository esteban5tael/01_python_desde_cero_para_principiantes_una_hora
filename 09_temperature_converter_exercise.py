# Este archivo es un ejercicio práctico de conversión de temperatura en Python
# Autor: Juan Esteban (JEBC-DeV), Medellín, Colombia
# Cada línea está comentada para explicar su propósito y lógica
# El programa convierte temperaturas entre Celsius y Fahrenheit según la entrada del usuario

# Solicita al usuario que ingrese la temperatura como número decimal
temp = float(input("Introduce la temperatura a convertir: "))

# Solicita la escala de origen y convierte a mayúsculas para facilitar la comparación
scale = input("Introduce la escala a convertir Celsius (C) o Fahrenheit (F): ").upper()

# Evalúa si el usuario quiere convertir desde Fahrenheit
if scale == "F":
    # Aplica la fórmula para convertir de Fahrenheit a Celsius: (F - 32) * 5/9
    celsius = (temp - 32) * 5/9
    # Muestra el resultado de la conversión con un mensaje explicativo y detallado
    print(f"Conversión completada: {temp}°F equivalen a {celsius:.2f}°C")
    print(f"Fórmula aplicada: ({temp} - 32) × 5/9 = {celsius:.2f}")

# Evalúa si el usuario quiere convertir desde Celsius
elif scale == "C":
    # Aplica la fórmula para convertir de Celsius a Fahrenheit: (C * 9/5) + 32
    fahrenheit = (temp * 9/5) + 32
    # Muestra el resultado de la conversión con un mensaje explicativo y detallado
    print(f"Conversión completada: {temp}°C equivalen a {fahrenheit:.2f}°F")
    print(f"Fórmula aplicada: ({temp} × 9/5) + 32 = {fahrenheit:.2f}")

# Maneja el caso cuando el usuario ingresa una escala no válida
else:
    # Informa al usuario sobre el error y las opciones válidas
    print(f"Error: La escala '{scale}' no es reconocida.")
    print("Por favor, usa 'C' para Celsius o 'F' para Fahrenheit.")
    print("Ejemplo: Si quieres convertir 25°C a Fahrenheit, ingresa 'C'")