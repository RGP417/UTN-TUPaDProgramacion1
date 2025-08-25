#EJERCICIO 1

print ("punto 1")
print ("Hola Mundo!")

#EJERCICIO 2

print ("punto 2")
print ("Cuál es su nombre?")
nombre = input ()
print ("hola " + nombre+"!")

#EJERCICIO 3

print ("punto 3")
print ("ingrese su nombre")
nombre = input()
print ("ingrese su apellido")
apellido = input()
print ("ingrese su edad")
edad = input()
print ("ingrese su nacionalidad")
nacionalidad = input()
print ("Soy " + nombre +" "+ apellido + ", tengo " + edad + " años y soy de " + nacionalidad)

#EJERCICIO 4

print ("punto 4")
print ("ingrese el radio de un círculo")
radio = float(input())
area = 3.1416 * radio**2
perimetro = 2 * 3.1416 * radio
print ("el area del círculo es " + str(area) + " cm2.")
print ("el perimetro del círculo es " + str(perimetro) + " cm.")

#EJERCICIO 5

print ("punto 5")
print ("Ingrese una cantidad de segundos")
segundos = float(input())
horas= (segundos/60)/60
print ("La cantidad de horas que dan esos segundos es de: " + str(horas))

#EJERCICIO 6

print("punto 6")
print("indique un número ")
numero = float(input())
tabla = [
    numero,
    2*numero,
    3*numero,
    4*numero,
    5*numero,
    6*numero,
    7*numero,
    8*numero,
    9*numero,
    10*numero
]

print("La tabla del " + str(numero) + "es: ")
print(tabla)
print("")

#EJERCICIO 7

print("Punto 7")
print("Proporcione un número entero")
numero1 = int(input())
print("Proporcione otro número entero")
numero2 = int(input())
print("el resultado de sumarlos, dividirlos, multiplicarlos y restarlos es: ")
tabla = [
    numero1 + numero2,
    numero1 / numero2,
    numero1 * numero2,
    numero1 - numero2
]
print(tabla)
print("")

#EJERCICIO 8 

print("ejercicio 8")
print("")
print("Proporcione su altura en metros")
altura = float(input())
print("Proporcione su peso en kilos")
peso = float(input())
imc = peso/(altura**2)
print("Su IMC es de: " + str(imc))
print("")

#EJERCICIO 9

print("Punto 9")
print("")
print("Ingrese una temperatura en grados celsius (solo el numero)")
temperatura_celsius = float(input())
temperatura_farenheit = ((9/5)*temperatura_celsius) + 32
print("La temperatura en Farenheit es de " + str(temperatura_farenheit))
print("")

#EJERCICIO 10

print("punto 10")
print("")
print("Ingrese el primer numero")
numero = float(input())
print("Ingrese el segundo")
numero1 = float(input())
print("ingrese el tercero")
numero2 = float(input())
promedio = ((numero + numero1 + numero2)/3)
print("El promedio de sus numeros es de: " + str(promedio))