# Variables iniciales del juego
intentos = 0
adivina = 5
respuesta = 0

# El juego se repite hasta que el usuario confirme el acierto
while respuesta != 3:
    intentos = intentos + 1

    print("Mi numero es:", adivina)
    print("1 = Alto")
    print("2 = Bajo")
    print("3 = Acierto")

    respuesta = int(input("¿Que respondes? "))

    # Modificar el numero segun la pista del usuario
    if respuesta == 1:
        adivina = adivina - 1
    elif respuesta == 2:
        adivina = adivina + 1

# Mostrar los resultados
print("¡Adivine tu numero!")
print("Numero de intentos:", intentos)