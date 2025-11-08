#Nivel Básico (1–7)
#1. Declaración simple: Crea tres variables (nombre, edad, altura) y asígnales valores adecuados. Imprime sus valores.
#2. Identificar tipo: Declara variables de tipo entero, flotante, cadena y booleano. Usa type() para mostrar su tipo.
#3. Concatenación: Declara dos variables de texto con tu nombre y apellido. Combínalas en una sola variable e imprímela.
#4. Operaciones numéricas: Declara dos variables numéricas y muestra la suma, resta, multiplicación y división.
#5. Booleanos: Crea dos variables booleanas y usa operadore

nombre = "steban" 
print("mi nombre es:", nombre)

nombre = "amanda"
print("mi nombre es:", nombre)

edad = "25"
print("mi edad es de", edad, "años")

edad = "22"
print("mi edad es de", edad, "años")

altura = 170
print("mi altura es de", altura, "centimetros")

altura = 156
print("mi altura es de", altura, "centimetros")

#2==============================================================
a = 7
b = 8
print("a + b es igual a", a+b)
print("a es de tipo", type(a))

a = 5.4
b = 3.3
print("a + b es igual a", a+b)
print("a es de tipo", type(a))

libro = "El Tunel"
print(" mi libro favorito es", libro)
print("libro es de tipo ", type(libro))

s = 20
m = 30

print("s == m", s==m)
print("s != m", s!=m) 
print("s == m de tipo", type(s==m))

#3==========================================
nombre = "Steban "
apellido = "Garcia"

print("mi nombre y apellido son", nombre + apellido)

nombre = "Amanda "
apellido = "Aroca"

print("Mi nombre y mi apellido son ", nombre + apellido)


#4==========================================

k = 60
g = 74

print("la suma de k + g es:", k+g )
print("la resta de k - g es:", k-g )
print("la multiplicacion de k * g es:", k*g)
print("la division de k / g es:", k/g)



#5==========================================

p = True
u = False

print("p AND u", p and u)
print("p OR u", p or u)
print("p NOT u", p is not u)



