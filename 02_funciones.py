# Funciones

## Ej: Crea una lista en mayusculas con los nombres de los nºs que comiencen por determinada letra:
lista1 = ["uno", "dos", "tres", "cuatro", "cinco", "treinta"]

## Para la letra C:
lista_C = []
for element in lista1:
    if element[0] == "c":
        lista_C.append(element.upper())
print(lista_C)


## Creo una función para cualquier letra:
def mi_funcion(lista, inicial, mayuscula):
    lista_out = []
    for element in lista:
        if element[0] == inicial:
            if mayuscula == True:
                lista_out.append(element.upper())
            else:
                lista_out.append(element.lower())
    return lista_out

lista1 = ["uno", "dos", "tres", "cuatro", "cinco", "treinta"]
print (mi_funcion(lista1, "t", True))

### Podemos asignar en la definición de la función, valores ya estáticos para 
### uno o varios parámetros de la función
# 1. Escribe una función en Python llamada sumar que tome dos números como argumentos 
# y devuelva su suma.
def sumar(x, y):
    return(x+y)

print(sumar(5, 3))

# 2. Crea una función llamada es_par que reciba un número como argumento y devuelva 
# True si el número es par, y False si es impar.
def es_par(numero):
    return numero % 2 == 0

print(es_par(4))
print(es_par(5))

# 3. Desarrolla una función llamada factorial que tome un número entero y devuelva el
# factorial de ese número. Recuerda que el factorial de un número n es el producto de
# todos los enteros positivos menores o iguales a n.
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial (n-1)

print(factorial(5))

# 4.Escribe una función que reciba una cadena de texto y la devuelva invertida.
def invertir_cadena (cadena):
    return(cadena[::-1])

print(invertir_cadena("hola hola"))

# 5. Crea una función primos_en_intervalo que reciba dos números enteros (inicio y fin) y
# devuelva una lista con todos los números primos entre esos dos valores (inclusive).

def primos_en_intervalo(n, y):
    num_primos = []
    for num in range(n, y+1):
        if num > 1:
            es_primo = True
            for i in range(2, num):
                if num % i == 0:
                    es_primo = False
                    break
            if es_primo:
                num_primos.append(num)
    return num_primos
            
print(primos_en_intervalo(1, 10))

    
# 6. Desarrolla una función fibonacci_hasta que tome un número entero n y devuelva una
# lista con la serie de Fibonacci hasta el n-ésimo término.

def fibonacci_hasta(n):
    if n <= 0:
        return[]
    
    elif n == 1:
        return [0]
    fib = [0,1]
    while len(fib) < n:
        fib.append(fib[-1]+fib[-2])
    return fib

print(fibonacci_hasta(15))
# 7. Crea una función contar_palabras que tome una cadena de texto y devuelva un
# diccionario, donde cada palabra única es una clave y su valor es la frecuencia de
# aparición en la cadena.
def contar_palabras(cadena):
    palabras = cadena.split()
    contador = {}
    for palabra in palabras:
        if palabra in contador:
            contador[palabra] += 1
        else:
            contador[palabra] = 1
    return contador

print(contar_palabras("manzana pera manzana limon pera pera limon"))
# 8. Escribe una función filtrar_por_longitud que reciba una lista de palabras y un 
# número entero n, y devuelva una nueva lista con aquellas palabras que tengan n o 
# más letras.
def filtrar_por_longitud(lista, n):
    nueva_lista = []
    for element in lista:
        if len(element) >= n:
            nueva_lista.append(element)
    return nueva_lista

print(filtrar_por_longitud(["hola", "yo", "tu"],3))


# 9. Desarrolla una función lista_a_diccionario que tome una lista de diccionarios y
# devuelva un diccionario de listas, agrupando los valores de cada clave común en una
# lista.
def lista_a_diccionario(lista_dicc):
    resultado = {}
    for dicc in lista_dicc:
        for clave, valor in dicc.items():
            if clave in resultado:
                resultado[clave].append(valor)
            else:
                resultado[clave] = [valor]
    return resultado


lista_ejemplo = [{"nombre": "Ana", "edad": 25}, {"nombre": "Luis", "edad": 30}]

print(lista_a_diccionario(lista_ejemplo))










