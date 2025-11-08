# 1 Promedio: Solicita tres números e imprime el promedio.
# 2 Módulo: Pide dos números y muestra el residuo de su división.
# 3 Comparación: Solicita dos números y determina si son iguales, mayores o menores entre sí.
# 4 Nota aprobatoria: Ingresa una calificación y verifica si es mayor o igual a 3.0.
# 5 Número par o impar: Usa operadores relacionales y módulo para determinar si un número es par o impar.
# 6 Rango de edad: Verifica si una persona tiene entre 18 y 30 años (inclusive).
# 7 Negación: Pregunta si llueve y usa not para imprimir si NO está lloviendo.
# 8 Incremento: Declara una variable contador=0, incrementa en 1 cinco veces usando += e imprime el resultado.
# 9 División acumulada: Empieza con un número 100 y divídelo entre 2 tres veces usando /=.
# 10 Desplazamiento: Dado un número, muestra el resultado al desplazar sus bits a la izquierda (<<) y a la derecha (>>) una posición.


#1===============================================================================
print("PROMEDIO")
numero_1 = int(input("ingresa el primer numero para promediar:"))
numero_2 = int(input("ingresa el segundo numero para promediar:"))
numero_3 = int(input("ingresa el tercer numero para promediar:"))
promedio = (numero_1 + numero_2 + numero_3) / 3
print("El promedio de los 3 numeros ingresados es:", promedio)

#2===============================================================================
print("MODULO")
number_1 = int(input("ingrese un numero:"))
number_2 = int(input("ingrese un numero:"))
residuo = number_1 % number_2
print("el residuo entre ", number_1, "y", number_2, "es:", residuo )

#3===============================================================================
print("COMPARACION")
numb_1 = int(input("ingrese un numero:"))
numb_2 = int(input("ingrese un numero:"))
if numb_1 > numb_2:
    print("el primer numero es mayor al segundo")
elif numb_1 < numb_2:
    print("el primer numero es menor al segundo")
else:
    print("ambos numeros son iguales")

#4===============================================================================
print("NOTA APROBATORIA")
calificacion = float(input("ingrese su nota"))
if calificacion >= 3.0:
    print("nota aprobada. felicidades")
else:
    print("materia reprobada")

#5===============================================================================
print("NUMERO PAR O IMPAR")
numero = int(input("ingrese el numero:"))
if numero % 2 == 0:
    print("el numero", numero, "es par")
else:
    print("el numero", numero, "es impar")

#6===============================================================================
print("RANGO DE EDAD ")
edad = int(input("ingrese su edad "))
if edad >= 18 and edad <= 30:
    print("tu edad si esta en el rango de 18 a 30 años ")
else:
    print("no estas en el rango de edad ")

#7===============================================================================
print("NEGACION")
lluvia = input("esta lloviendo?")
lluvia + lluvia.lower()
if not (lluvia == "si"):
    print("actualmente no esta lloviendo")
else:
    print("actualmente llueve")

#8===============================================================================
print("INCREMENTO")
contador = 0 
contador += 1
contador += 1
contador += 1
contador += 1
contador += 1
print("el final del contador es:", contador)

#9===============================================================================
print("DIVISION ACUMULADA")
numer0 = 100
numer0 /= 2
numer0 /= 2
numer0 /= 2
print("el resultado es:", numer0)

#10==============================================================================
print("DESPLAZAMIENTO")
numer = int(input("ingrese el numero: "))
izquierda = numer <<1
derecha = numer >>1
print("numero original:", numer)
print("desplazado a la izquierda", izquierda)
print("desplazado a la derecha", derecha)

