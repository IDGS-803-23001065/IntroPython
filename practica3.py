# pedir un numero y mostrar la tabla de multiplicar del numero

num = int(input("Ingresa un numero: "))

for i in range(1, 11):
    res = num * i
    print(f"{num} x {i} = {res}")
