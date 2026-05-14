***PARTE A: ***

1.- B
2.- B
3.- B
4.- B
5.- B
6.- B
7.- B
8.- B
9.- C
10.-C
11.- C
12.- B
13.- C
14.- B
15.- B

***PARTE B:***

- PREGUNTA 1:
Un algoritmo es una sucesión de pasos que se siguen para resolver un tipo de problema, por ejemplo: 
-- Obtener un promedio de una lista de calificaciones, donde se debe sumar todos los datos de esta lista, y seguidamente dividirlos sobre el número de datos totales que hay en la lista. 

- PREGUNTA 2:
En funciones se llega a utilizar return, para que guarde el valor que va a resultar de la función para una utilidad futura, mientras que print solo muestra algo, por ejemplo un resultado aparte que se obtiene en una función.

- PREGUNTA 3: 
El scope de una variable es hasta donde se puede usar una sola variable, en python están las variables locales, las cuales su utilidad solo se da dentro de una función, mientras que las variables globales existen fuera de las funciones y pueden ser llamadas para cumplir un objetivo concreto. 

- PREGUNTA 4: 
Una lista en python es un conjunto de elementos que pueden pertenecer a un grupo o pueden ser distintos, por ejemplo puede ser una lista de puros str, o de int. Tienen la función de almacenar datos.

#Creo una lista vacia
lista = []

#Pongo cuantos datos van a haber en la lista
max_datos = int(input("Cuantos datos vas a agregar???"))

#Agrego los datos sabiendo que hay un lim de datos gracias al for
for n in range(0, max_datos + 1):
    dato = input('Ingresa los datos: ')
    lista.append(dato)

print(lista)

- PREGUNTA 5: 
El método __init__ funciona para ubicar parámetros que van a estar presente en una función padre e hija, junto a esta existe "self", que sirve para guardar las variables presentes en la función __init__, para usarlas en otras funciones en una clase. 