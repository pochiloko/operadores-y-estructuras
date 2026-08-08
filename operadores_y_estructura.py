#operadores y estructura de controlfds



print ("Operadores aritméticos")
print(f"Suma: 5 + 3 = {5 + 3}") #este es el operador de suma
print(f"Resta: 5 - 3 = {5 - 3}") #este es el operador de resta
print(f"Multiplicación: 5 * 3 = {5 * 3}") #este es el operador de multiplicación
print(f"División: 5 / 3 = {5 / 3}") #este es el operador de división
print(f"Módulo: 5 % 3 = {5 % 3}") #este es el operador de módulo
print(f"Exponente: 5 ** 3 = {5 ** 3}") #este es el operador de exponente

print("Operadores de comparación")
print(f"Igualdad: 5 == 3 = {5 == 3}") #este es el operador de igualdad ==
print(f"Desigualdad: 5 != 3 = {5 != 3}") #este es el operador de desigualdad !=
print(f"Mayor que: 5 > 3 = {5 > 3}") #este es el operador de mayor que
print(f"Menor que: 5 < 3 = {5 < 3}") #este es el operador de menor que
print(f"Mayor o igual que: 5 >= 3 = {5 >= 3}") #este es el operador de mayor o igual que
print(f"Menor o igual que: 5 <= 3 = {5 <= 3}") #este es el operador de menor o igual que

print("Operadores lógicos")
print(f"AND: 5 > 3 and 5 < 10 = {5 > 3 and 5 < 10}") #este es el operador AND, se cumplen ambas condiciones
print(f"OR: 5 > 3 or 5 < 10 = {5 > 3 or 5 < 10}") #este es el operador OR, se cumple al menos una condición
print(f"NOT: not(5 == 3) = {not(5 == 3)}") #este es el operador NOT, invierte el valor de la condición

print("Operadores de asignación")
my_age = 20 #este es el operador de asignación =, asigna el valor 20 a la variable my_age
print(my_age)
my_age += 5 #este es el operador de asignación +=, suma 5 a la variable my_age
print(my_age)
my_age -= 5 #este es el operador de asignación -=, resta 5 a la variable my_age
print(my_age)
my_age *= 5 #este es el operador de asignación *=, multiplica 5 a la variable my_age+
print(my_age)
my_age /= 5 #este es el operador de asignación /=, divide 5 a la variable my_age
print(my_age)
my_age %= 5 #este es el operador de asignación %=, obtiene el módulo de 5 a la variable my_age
print(my_age)
my_age **= 5 #este es el operador de asignación **=, eleva a la potencia de 5 a la variable my_age
print(my_age)
my_age //= 5 #este es el operador de asignación //=, obtiene la división entera de 5 a la variable my_age
print(my_age)

print("Operadores de identidad")#sirven para comparar si dos variables son el mismo objeto en memoria
my_new_age = 0.0
print(f"my_new_age es my_age: {my_new_age is my_age}") #este es el operador de identidad is, compara si my_new_age es el mismo objeto que my_age en este caso flase porque my_new_age no está definido
my_age = my_new_age
print("my_age is my_new_age : ", my_age is my_new_age) #este es el operador de identidad is, compara si my_age es el mismo objeto que my_new_age en este caso true porque my_age y my_new_age son el mismo objeto")
"""
el is seria el operador de identidad, que compara si dos variables son el mismo objeto en memoria.
en cambio el is not seria el operador de identidad, que compara si dos variables no son el mismo objeto en memoria.
"""

print("operadores de pertenencia")#sirven para comprobar si un valor está presente en una secuencia (como una lista, una tupla, un conjunto o un diccionario)
"""
el in seria el operador de pertenencia, 
que comprueba si un valor está presente en una secuencia 
(como una lista, una tupla, un conjunto o un diccionario).
"""
print(f"'0'in '2026': {'0'in '2026'}") #este es el operador de pertenencia in, comprueba si '0' está presente en la cadena '2026' en este caso true porque '0' está presente en '2026'
"""
el not in seria el operador de pertenencia,
que comprueba si un valor no está presente en una secuencia 
(como una lista, una tupla, un conjunto o un diccionario).
"""
print(f"'0' not in '2026': {'0' not in '2026'}") #este es el operador de pertenencia not in, comprueba si '0' no está presente en la cadena '2026' en este caso false porque '0' está presente en '2026'


print("estructuras de control")

print("Estructura de control condicionales")
"""
el if seria la estructura de control condicional, que permite ejecutar un bloque de código si se cumple una condición.
el else seria la estructura de control condicional, que permite ejecutar un bloque de código si no se cumple una condición.
el elif seria la estructura de control condicional, que permite ejecutar un bloque de código si se cumple una condición y otra condición.
"""
roger = "cretino"
if roger == "ramos":
    print("roger es igual a ramos")
elif roger == "cretino":
    print("roger es igual a cretino")
else:
    print("roger no es igual a ramos")

print("estructuras de control interativas")
"""
el for seria la estructura de control iterativa, que permite ejecutar un bloque de código un número determinado de veces.
el while seria la estructura de control iterativa, que permite ejecutar un bloque de código mientras se cumpla una condición.
"""
for i in range (21):
    print(i)
i = 2
while i <= 21:
    print(i) 
    i += 2

print("estructura de control de manejo de excepciones")
"""
es el famoso try except, que permite manejar las excepciones que se puedan 
producir en un bloque de código sin que el programa se detenga.
finally seria la estructura de control de manejo de excepciones, que permite ejecutar un bloque de código siempre, 
independientemente de si se ha producido una excepción o no.
"""
try:
    print(10/0)
except :
    print("se ha producido un error") # en este caso saltaria el except porque se esta intentando dividir entre 0, lo cual no es posible

try:
    print(10/2)
except :
    print("se ha producido un error")# en este caso no saltaria el except porque se esta intentando dividir entre 2, lo cual es posible

finally:
    print("esto se ejecuta siempre") # en este caso se ejecutaria siempre, independientemente de si se ha producido una excepción o no

print("ejercicio")
#Crea un programa que imprima por consola todos los números comprendidos entre 10 y 55 (incluidos), pares, y que no son ni el 16 ni múltiplos de 3

try:
    for x in range (10, 56):
       if x % 2 == 0 and x != 16 and x % 3 != 0:
        print(x)
except:
    print("se ha producido un error")

