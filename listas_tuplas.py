#listas en python
#las listas son datos que tienen como caracteristicas ser mutables
#las listas son ordenadas
estudiantes = ["ERIK", "ZULETA", "ANGIE", "KAROL", "leonardo"]
print(estudiantes)#imprimir la lista
print(len(estudiantes))#imprimir la cantidad de datos de la lista
print(estudiantes[2])#imprimir la pocision de la lista
estudiantes[2] = "LORENA"#modificar o mutar una lista
print(estudiantes)#imprimir la lista de nuevo
estudiantes.append("DIEGO")#append sirve para agregar un objeto a la linea 
print(estudiantes)
estudiantes.remove("ERIK")#remove sirve para eliminar un objeto de la lista
print(estudiantes)
del estudiantes[3]#del sirve para eliminar una pocision 
print(estudiantes)
print("Mostrar todas las frutas")
for estudiantes in estudiantes:
    print(" ", estudiantes)
#================================================================
#==============================TUPLAS============================
#================================================================
#LAS TUPLAS SON ORDENADAS
#LAS TUPLAS NO SON MUTABLES
#LAS TUPLAS SE DEFINEN CON ()
#EJEMPLO
equipos = ("NACIONAL", "MILLONARIOS", "SANTAFE", "JUNIOR", "AMERICA", "TOLIMA")
print(equipos)
print("el equpo es ", equipos[3])#muestra la pocision del dato de la lista

