# Ejercicio 1: Crear un programa que imprima por pantalla el mensaje: “Hola Mundo!”.

print("Hola mundo!")


# Ejercicio 2: Crear un programa que pida al usuario su nombre e imprima por pantalla un saludo usando
# el nombre ingresado. Por ejemplo: si el usuario ingresa “Marcos”, el programa debe imprimir
# por pantalla “Hola Marcos!”. Consejo: esto será más sencillo si utilizas print(f…) para
# realizar la impresión por pantalla.

nombre= input("ingrese su nombre: ")

print(f"Hola {nombre}")


# Ejercicio 3:

nombre= input("Ingrese su nombre: ")
apellido= input("Ingrese su apellido: ")
edad= int(input("Ingrese su edad: "))
residencia= input("Ingrese su pais de residencia: ")

print(f"Soy {nombre} {apellido}, tengo {edad} años y vivo en {residencia}")


# Ejercicio 4: Crear un programa que pida al usuario el radio de un círculo e imprima por pantalla su área y su perímetro.

radio= float(input("Ingrese el radio del circulo: "))

area= 3.14 * radio**2   
perimetro= 2 * 3.14 * radio

print(f"Gracias, su area es de: {area} y su perimetro es de {perimetro}")



# Ejercicio 5:

segundos= int(input("Ingrese una cantidad de segundos: "))

horas= segundos/3600

print(f"Esa cantidad de segundos equivalen a {horas} horas")



# Ejercicio 6:

numero= int(input("Ingrese un número para ver su tabla: "))

for i in range(1,11):
 print(f"{numero} x {i} = {numero * i}")



 # Ejercicio 7:

num1=0
num2=0

while (num1==0) or (num2==0):
 print("Ingrese dos numeros distintos a 0 por favor")
 num1=int(input("Ingrese el primer numero: "))
 num2=int(input("Ingrese un segundo numero: "))

suma= num1 + num2
resta= num1 - num2
mult= num1 * num2
div= num1 / num2

print(f"Gracias la suma de los dos números es {suma} \n su resta es {resta},\n su multiplicacion da {mult}, \n su division da {div}")



# Ejercicio 8:


altura=float(input("Ingrese su altura: "))
peso=float(input("Ingrese su peso: "))

imc= peso/(altura**2)
print(f"Su IMC es de {imc}")



#Ejercicio 9:

temp=float(input("Ingrese una temperatura en centigrados para pasar a Farenheit: "))

fahren= 9/5 * temp + 32

print(f"Su temperatura equivalente en Fahrenheit es: {fahren:.1f}°F") #El .1f hace que muestre un numero mas corto.


#Ejercicio 10:

print("Se mostrara el promedio de los siguientes tres numeros")
pri=int(input("Ingrese el primer numero: "))
sec=int(input("Ingrese el segundo numero: "))
ter=int(input("Ingrese el tercer numero: "))

promedio=(pri+sec+ter)/3

print(f"El promedio es: {promedio}")