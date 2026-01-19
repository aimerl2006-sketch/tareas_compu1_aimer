""" Algoritmo de operaciones con dos numeros, tarea foro
Estudiante: Aimer Lopez 
Exp: 2024200174 
Descripción: Ingresar 2 números enteros, valida la entrada, 
             y calcula Suma, Resta, Multiplicación, División y Potencia.
"""

print("Holis, bienvenidos")


# Inicializacion de variables de entrada
numero1 = 0
numero2 = 0

# Incializacion de variables de salida
resultado_suma = 0
resultado_resta = 0
resultado_multiplicacion = 0
resultado_division = 0.0 
resultado_potencia = 0.0 

# Entrada de datos y validaciones

"""La estructura 'try-except'(La seque de gemini) me funciona para
validar si ingreso texto o decimales. Quisiera que este algoritmo funcionara con 
cualquief número entero, tanto positivo como negativo, pero isdigit() no funciona con enteros negativos"""

while True:
    try:
        numero1 = int(input("Ingrese el primer numero"))
        break
    except ValueError:
        print(" Debes ingresar un numero entero. Por favor colocar de nuevo.")

while True:
    try:
        numero2 = int(input("Ingrese el segundo numero"))
        break
    except ValueError:
        print("Debes ingresar un numero entero. Por favor colocar de nuevo.")



# apartado para los calculos 

resultado_suma = numero1 + numero2
resultado_resta = numero1 - numero2
resultado_multiplicacion = numero1 * numero2
resultado_potencia = numero1 ** numero2

if numero2 == 0:
    resultado_division = "La division es indefinida"
else:
    resultado_division = numero1 / numero2

# Salida de las variales obtenidas

print(f"Suma ({numero1} + {numero2}): {resultado_suma}")

print(f" Resta ({numero1} - {numero2}): {resultado_resta}")

print(f" Multiplicación ({numero1} * {numero2}): {resultado_multiplicacion}")

print(f" División ({numero1} / {numero2}): {resultado_division}")

print(f"Potencia ({numero1} ** {numero2}): {resultado_potencia}")

print("Gracias por ver mi algoritmo, los tqm, att: Aimer")
