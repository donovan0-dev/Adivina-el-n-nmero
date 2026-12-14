Adivina el Número

# Descripción del proyecto

Adivina el Número es un proyecto desarrollado en Python para la asignatura de Lógica y Organización de Procesos. Consiste en un programa que busca descubrir el número que el usuario tiene en mente mediante una serie de intentos basados en el algoritmo de búsqueda binaria.

La idea principal es aplicar los conceptos de lógica de programación en una solución funcional, utilizando estructuras de control, funciones y validaciones para organizar el proceso y garantizar un funcionamiento adecuado.

# Objetivo

Desarrollar una aplicación de consola que permita identificar un número dentro de un rango establecido por el usuario, aplicando búsqueda binaria para reducir progresivamente las posibilidades y encontrar la respuesta en la menor cantidad de intentos posible.

# Funcionamiento del programa

Al iniciar, el programa solicita al usuario un límite superior para establecer el rango de búsqueda. A continuación, el usuario piensa un número dentro de ese intervalo y proporciona pistas según cada intento del programa:

- El número pensado es menor que el propuesto.
- El número pensado es mayor que el propuesto.
- El número propuesto es correcto.

Con cada respuesta, el programa ajusta los límites del rango y realiza un nuevo intento. Una vez encontrado el número, muestra el resultado y la cantidad de intentos utilizados. También permite iniciar una nueva partida.

## Desarrollo y conceptos aplicados

Para construir el programa se emplearon los siguientes conceptos:

- Funciones: permiten dividir el código en bloques con responsabilidades específicas.
- Variables: almacenan los límites de búsqueda, los intentos y las respuestas del usuario.
- Estructuras condicionales: determinan las acciones que debe ejecutar el programa según cada respuesta.
- Ciclos: permiten repetir los intentos y controlar la continuidad de las partidas.
- Validación y manejo de excepciones: permiten controlar entradas incorrectas y evitar interrupciones inesperadas.

El algoritmo central es la búsqueda binaria, que divide progresivamente el rango de búsqueda en dos partes. De esta manera, no es necesario revisar cada número individualmente.

# Consideraciones y limitaciones

El programa funciona mediante consola y depende de las pistas proporcionadas por el usuario. Por ello, la precisión de los resultados está relacionada con que las respuestas sean coherentes con el número pensado. Además, contempla la detección de pistas contradictorias para finalizar una partida cuando ya no existe una solución posible.

# Estructura del repositorio

- version_anterior: contiene los archivos correspondientes a la primera etapa del proyecto.
- version_final: contiene la implementación final del programa, junto con su presentación y material audiovisual de exposición.

# Ejecución

Para ejecutar el proyecto se necesita tener Python 3 instalado. Basta con abrir una terminal en la ubicación del archivo y ejecutar:
python adivina_el_numero.py

