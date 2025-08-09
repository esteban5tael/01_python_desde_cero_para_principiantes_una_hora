# """
# Este archivo muestra ejemplos de métodos de strings en Python.
# Creado para JEBC-DeV, estudiante en Medellín, Colombia.
# """

my_text = "Hello Juan"
# Definimos un texto inicial para practicar métodos de string

print(my_text.upper())
# Convierte todo el texto a mayúsculas y lo imprime

print(my_text.lower())
# Convierte todo el texto a minúsculas y lo imprime

print(my_text.find("llo"))
# Busca la subcadena 'llo' y retorna el índice donde inicia (o -1 si no existe)

print(my_text.find("Llo"))
# Busca la subcadena 'Llo' (diferente por la mayúscula), retorna -1 si no la encuentra

new_text = my_text.replace("Juan", "JEBC-DeV")
# Reemplaza 'Juan' por 'JEBC-DeV' en el texto y guarda el resultado en new_text

print(new_text)
# Imprime el texto modificado

print("Juan" in my_text)
# Verifica si 'Juan' está presente en el texto original, retorna True o False
my_text="Hello Juan"
print(my_text.upper())
print(my_text.lower())
print(my_text.find("llo"))
print(my_text.find("Llo"))

new_text=my_text.replace("Juan", "JEBC-DeV")
print(new_text)

print("Juan" in my_text)