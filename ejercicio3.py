print("calculadora")

a = int(input("Ingrese un numero:  "))
b = int(input("Ingrese otro numero:  "))

print("operaciones")
print("1- Sumar")
print("2- Restar")
print("3- Multiplicar")
print("4- Dividir")
opcion = int(input("ingrese la operacion que desea realizar:  "))

if opcion == 1:
    resultado = a +  b
elif opcion == 2:
    resultado = a - b
elif opcion == 3:
    resultado = a * b
elif opcion == 4:
    if b !=0:
        resultado = a / b
    else:
        resultado = "las ligas mayores quedan por el otro lado crack"
else:
    resultado = "opcion no valida"
print("El resultado es: ", resultado)
