# PROYECTO FINAL (ÚLTIMA VERSION): "ADIVINA EL NUMERO"

def obtener_numero(mensaje, minimo):
    """Solicita un numero entero y valida su entrada."""
    while True:
        try:
            numero = int(input(mensaje))

            if numero < minimo:
                print(f"El numero debe ser mayor o igual a {minimo}.")
            else:
                return numero

        except ValueError:
            print("Entrada no valida. Introduce un numero entero.")


def obtener_respuesta():
    """Solicita y valida la pista del usuario."""
    while True:
        print("\n1 = Mi numero es menor")
        print("2 = Mi numero es mayor")
        print("3 = Correcto")

        respuesta = input("¿Que respondes? ").strip()

        if respuesta in ("1", "2", "3"):
            return int(respuesta)

        print("Respuesta no valida. Elige 1, 2 o 3.")


def jugar():
    """Ejecuta una partida del juego."""
    print("       ADIVINA EL NUMERO")
    print("Piensa en un numero y yo intentare adivinarlo.")
    limite = obtener_numero(
        "\nIntroduce el limite superior del rango (minimo 2): ", 2
    )

    minimo = 1
    maximo = limite
    intentos = 0

    print(f"\nPiensa en un numero entre 1 y {limite}.")
    print("Responde segun las indicaciones para ayudarme.")

    while minimo <= maximo:
        adivina = (minimo + maximo) // 2
        intentos += 1

        print(f"\nMi intento numero {intentos}: {adivina}")

        respuesta = obtener_respuesta()

        if respuesta == 3:
            print("\n¡He adivinado tu numero!")
            print(f"Numero de intentos: {intentos}")
            return

        elif respuesta == 1:
            maximo = adivina - 1

        elif respuesta == 2:
            minimo = adivina + 1

        if minimo > maximo:
            print("\nLas pistas proporcionadas son contradictorias.")
            print("No existe un numero posible dentro del rango restante.")
            print("La partida ha terminado.")
            return


def main():
    """Controla el inicio y la repeticion de las partidas."""
    print("Bienvenido a Adivina el numero")

    while True:
        jugar()

        print("\n¿Deseas jugar nuevamente?")
        repetir = input("Escribe S para continuar o N para salir: ")
        repetir = repetir.strip().lower()

        while repetir not in ("s", "n"):
            repetir = input("Respuesta no valida. Escribe S o N: ")
            repetir = repetir.strip().lower()

        if repetir == "n":
            print("\nGracias por jugar.")
            break


if __name__ == "__main__":
    main()
