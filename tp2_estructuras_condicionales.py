# Actividad 1

edad=int(input("Ingrese su edad: "))

if edad > 18:
 print("Es Mayor de edad")


# Actividad 2

nota=int(input("Ingrese su nota: "))

if nota >= 6:
  print=("Aprobado")
else:
  print=("Desaprobado")


# Actividad 3

numpar=int(input("Por favor ingrese un número par: "))

while numpar % 2 != 0:
  numpar=int(input("Por favor, ingrese un número par "))

print("Ha ingresado un número par!")


# Actividad 4

edad1=int(input("Ingrese su edad: "))

if edad1<12:
   print("es un niño")
elif edad1 >= 12 and edad < 18:
   print("es un adolescente")
elif edad1 >= 18 and edad < 30:
   print("es un adulto joven")
elif edad1 >= 30:
   print("es un adulto")

# Actividad 5

password=input("ingrese una contraseña entre 8 y 14 caracteres: ")
caract=len(password)

if caract >= 8 and caract <= 14:
   print("Ha ingresado una contraseña correcta")
else:
   print("Por favor, ingrese una contraseña de entre 8 y 14 caracteres")


# Actividad 6

kwh=(int(input("ingrese su consumo mensual de energia eléctrica ")))


if kwh<150:
   print("Consumo bajo")
elif kwh >= 150 and kwh <= 300:
   print("Consumo medio")
elif kwh > 300:
   print("Consumo alto")


if kwh >= 500:
   print("Considere medidas de ahorro energético")

# Actividad 7

frase=(input("Ingrese una frase: "))


if frase[-1].lower() in "aeiou":
   print(frase+"!")
else:
    print(frase)

# Actividad 8

name=input("ingrese su nombre ")
opt=int(input("ingrese: \n 1 Si quiere su nombre en mayúsculas. Por ejemplo: PEDRO. \n 2 Si quiere su nombre en minúsculas. Por ejemplo: pedro. \n 3 Si quiere su nombre con la primera letra mayúscula. Por ejemplo: Pedro. \n"))

if opt == 1:
   print(name.upper())
elif opt==2:
   print(name.lower())
elif opt==3:
   print(name.title())

# Actividad 9

magnitud = float(input("Ingrese la magnitud del terremoto: "))

if magnitud < 3:
    print("Muy leve - (imperceptible).")
elif 3 <= magnitud < 4:
    print("Leve - (ligeramente perceptible).")
elif 4 <= magnitud < 5:
    print("Moderado - (sentido por personas, pero generalmente no causa daños).")
elif 5 <= magnitud < 6:
    print("Fuerte - (puede causar daños en estructuras débiles).")
elif 6 <= magnitud < 7:
    print("Muy Fuerte - (puede causar daños significativos).")
else:
    print("Extremo (puede causar graves daños a gran escala).")

# Actividad 10

hemisferio = input("¿En qué hemisferio se encuentra? (N/S): ").upper()
mes = int(input("Ingrese el número del mes (1-12): "))
dia = int(input("Ingrese el número del día (1-31): "))

estacion = ""


if (mes == 12 and dia >= 21) or (mes <= 2) or (mes == 3 and dia <= 20):
    # Periodo: 21 Dic al 20 Mar
    if hemisferio == "N":
        estacion = "Invierno"
    else:
        estacion = "Verano"

elif (mes == 3 and dia >= 21) or (mes <= 5) or (mes == 6 and dia <= 20):
    # Periodo: 21 Mar al 20 Jun
    if hemisferio == "N":
        estacion = "Primavera"
    else:
        estacion = "Otoño"

elif (mes == 6 and dia >= 21) or (mes <= 8) or (mes == 9 and dia <= 20):
    # Periodo: 21 Jun al 20 Sep
    if hemisferio == "N":
        estacion = "Verano"
    else:
        estacion = "Invierno"

elif (mes == 9 and dia >= 21) or (mes <= 11) or (mes == 12 and dia <= 20):
    # Periodo: 21 Sep al 20 Dic
    if hemisferio == "N":
        estacion = "Otoño"
    else:
        estacion = "Primavera"


if estacion != "": #por si el dato ingresado esta fuera de los parametros 
    print(f"Usted se encuentra en: {estacion}")
else:
    print("Datos ingresados incorrectos.")


