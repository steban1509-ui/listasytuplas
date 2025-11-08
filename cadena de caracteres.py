#La cadena de caracteres seb refiere a una serie de datos que ocupan un espacio de memoria
#Ejemplo la letra A,1,?;JM= y si se unen se forman cadenas de caracteres 
#:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
print("Hola Mundo")
print("Steban Garcia")
curso = "programacion uno"
print ("su curso es: ", curso)
institucion = "SENA"
universidad = "SENA"
trimestre = 1,#variables tipo numero
#imprimir varias variables 
print ("su curso es:", curso, "su institucion es:", institucion, "su trimestre es:", trimestre)
print(len(institucion)) #el comando len sirve para contar los numeros de caracteres
print(len(curso))
#::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
print(curso.upper())#el comando upper sirve para poner la cadena en mayuzcula
print(curso.lower())#el comando lower sirve para poner la cadena en minusculas
#:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
print (institucion[0]) #los corchetes sirven para traer la posicion de la cadena  
print (institucion[1])
print (institucion[2])
print (institucion[3])
#:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
print(institucion[0:4]) #los corchetes y los dos puntos traen un rango de la cadena
#CONCATENAR
print((institucion + " " + curso).upper())
#Comparar una cadena 
print(curso == institucion) #FALSO
print(institucion == universidad)
print("Analisis y desarrollo de sistemas".replace("sistemas","software"))
