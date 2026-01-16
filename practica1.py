num1 = int(input("Ingresa el primer numero: "))
num2 = int(input("Ingresa el segundo numero: "))

num3 = 0
res = 0
op = ""

while num3 < num2:
    res += num1
    op += str(num1)
    if num3 < num2 - 1:
        op += " + "
    num3 += 1

print(op)
print("El resultado es: ", res)
