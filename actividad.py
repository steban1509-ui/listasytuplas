p_n = "Edgar" 
s_n = "Steban" 
p_a = "Garcia"
s_a = "Moreno"
correo = "@sena.edu.co"
print((p_n[0]+s_n[0]+p_a[0]+s_a[0]+correo).lower())


#======================================
# 1. Contar cuántos caracteres tiene la frase (incluyendo espacios)
frase = "Hola mundo"
print(len(frase))
# 2. Convertir el nombre a mayúsculas
nombre = "juan perez"
print(nombre.upper())
# 3. Contar cuántas veces aparece la letra "a" en el texto
texto = "La casa está vacía"
contador = texto.count("a")
print("la letra a aparece", contador, "veces")
# 4. Mostrar la palabra repetida 5 veces, separada por espacios
palabra = "Python "
print(palabra + palabra + palabra + palabra + palabra)
# 5. Mostrar la última letra de la cadena
mensaje = "Programación"
print(mensaje[11])
# 6. Mostrar la cadena al revés
cadena = "Hola Mundo"
print(cadena[::-1])
# 7. Reemplazar "Java" por "Python" en la frase
frase = "Me gusta Java"
print("Me gusta Java".replace("Java","Python"))
# 8. Mostrar solo los primeros 4 caracteres del título
titulo = "Introducción"
print(titulo[0:4])
# 9. Contar cuántas palabras tiene la oración (separadas por espacios)
oracion = "Python es divertido"
print(len(oracion))
# 10. Convertir la cadena a formato título → "El Señor De Los Anillos"
libro = "el señor de los anillos"
print(libro.title)
# 11. Quitar los espacios en blanco al inicio y al final del saludo
saludo = "   Hola mundo   "
saludo_sin_espacio = saludo.strip()
print(saludo_sin_espacio)
# 12. Verificar si la cadena contiene solo letras (sin números ni símbolos)
codigo = "Python3"
tiene_letras = codigo.isalpha()
print("el texto solo contiene letras", tiene_letras)
# 13. Mostrar las iniciales del nombre completo → "C.A.G."
nombre_completo = "Carlos Alberto García"
print(nombre_completo[0]+ nombre_completo [7] + nombre_completo[15])
# 14. Reemplazar las vocales con "_" (guion bajo)
frase = "Estoy aprendiendo Python"
print(''.join('_' if c.lower() in 'aeiou' else c for c in "Estoy aprendiendo Python"))
# 15. Crear un nombre de usuario con las 2 primeras letras del nombre + 3 últimas del apellido, en minúsculas
nombre = "Luis"
apellido = "Martínez"
print(nombre[0:2]+apellido[5:8])

