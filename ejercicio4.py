print("Conversor de temperaturas")

a = int(input("Ingrese la temperatuar:  "))

print("Conversiones de temperatura")
print("1- Celsius a Fahrenheit")
print("2- Fahrenheit a Celsius")
print("3- Celsius a Kelvin")
print("4- Kelvin a Celsius")
print("5- Fahrenheit a Kelvin")
print("6- Kelvin a Fahrenheit")
opcion = int(input("ingrese la conversion que desea realizar:  "))

if opcion == 1:
    resultado = (a * 9/5) + 32
elif opcion == 2:
    resultado = (a - 32) * 5/9
elif opcion == 3:
    resultado = a + 273.15
elif opcion == 4:
    resultado = a - 273.15
elif opcion == 5:
    resultado = (a - 32) * 5/9 + 273.15
elif opcion == 6:
    resultado = (a - 273.15) * 9/5 + 32
else:
    resultado = "opcion no valida"
print("La temperatuar es: ", resultado)