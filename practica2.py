'''
realizar un programa que nos permita realiza las operaciones basicas
suma resta multiplicacion y divicion utilizando una funciones para cada funcion pedir los parametros
primero el menu
despues los dos numeros
cuando se acabe debe regresar al menu y mostrar el resultado
'''

import os

def suma():
    os.system("cls")
    print(" SUMA ")
    num1 = int(input("Ingresa primer numero: "))
    num2 = int(input("Ingresa segundo numero: "))
    res = num1 + num2
    return res

def resta():
    os.system("cls")
    print(" RESTA ")
    num1 = int(input("Ingresa primer numero: "))
    num2 = int(input("Ingresa segundo numero: "))
    res = num1 - num2
    return res

def multiplicacion():
    os.system("cls")
    print(" MULTIPLICACION ")
    num1 = int(input("Ingresa primer numero: "))
    num2 = int(input("Ingresa segundo numero: "))
    res = num1 * num2
    return res

def division():
    os.system("cls")
    print(" DIVISION ")
    num1 = int(input("Ingresa primer numero: "))
    num2 = int(input("Ingresa segundo numero: "))
    if num2 != 0:
        res = num1 / num2
        return res
    else:
        print("No se puede dividir entre cero")
        return 0

def menu():
    while True:
        os.system("cls")
        print(" MENU PRINCIPAL ")
        print("1. Suma")
        print("2. Resta")
        print("3. Multiplicacion")
        print("4. Division")
        print("5. Salir")
        
        opcion = input("Selecciona una opcion: ")
        
        if opcion == "1":
            resultado = suma()
            print("El resultado es: ", resultado)
            os.system("pause")
            
        elif opcion == "2":
            resultado = resta()
            print("El resultado es: ", resultado)
            os.system("pause")
            
        elif opcion == "3":
            resultado = multiplicacion()
            print("El resultado es: ", resultado)
            os.system("pause")
            
        elif opcion == "4":
            resultado = division()
            print("El resultado es: ", resultado)
            os.system("pause")
            
        elif opcion == "5":
            print("Fin del Programa")
            break
            
        else:
            print("Opcion no valida")
            os.system("pause")

if __name__ == "__main__":
    menu()