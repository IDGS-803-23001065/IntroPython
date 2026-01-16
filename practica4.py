'''
Docstring for practica4
pedir al usuario que ingrese 20 numeros repetidos y sin repetir
los almacene en una lista y luego muestre la lista ordenada de menor a mayor,
tambien nos diga cuantos son repetidos y cuantas veces se repitieron
separar entre pareales e impares
'''

numerosUnicos = []
numIngresados = []
rep = {}
con = 0

while con < 20:
    num = int(input(f"Ingrese el número {con + 1}: "))
    numIngresados.append(num)
    if num in rep:
        rep[num] += 1
    else:
        rep[num] = 1

    if num not in numerosUnicos:
        numerosUnicos.append(num)

    con += 1

numerosUnicos.sort()

pares = []
impares = []

for n in numerosUnicos:
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)

numeros_repetidos = {k: v for k, v in rep.items() if v > 1}

print("\n Lista de todos los numeros:")
print(numIngresados)

print("\n Lista ordenada sin repetir:")
print(numerosUnicos)

print("\n Números repetidos y cuántas veces se repitieron:")
if numeros_repetidos:
    for num, veces in numeros_repetidos.items():
        print(f"El número {num} se repitió {veces} veces")
else:
    print("No hubo números repetidos")

print("\n Números pares:")
print(pares)

print("\n Números impares:")
print(impares)