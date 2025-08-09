# Este archivo muestra cómo obtener datos del usuario usando input en Python
# Autor: Juan Esteban (JEBC-DeV), Medellín, Colombia
# Cada línea está comentada para explicar su propósito y lógica
# Ideal para principiantes que desean aprender a interactuar con el usuario desde consola

# Solicita al usuario que ingrese su nombre y lo almacena en la variable user_name
user_name = input("Indícame tu nombre: \n")

# Solicita al usuario que ingrese su edad y la almacena en la variable user_age
user_age = input("Indícame tu edad: \n")

# Muestra un saludo personalizado usando los datos ingresados por el usuario
print(f"Hola, {user_name}! Tu edad es: {user_age}")

# Muestra el tipo de dato almacenado en la variable user_name
print(f"El tipo de dato de user_name es: {type(user_name)}")

# Muestra el tipo de dato almacenado en la variable user_age
print(f"El tipo de dato de user_age es: {type(user_age)}")
