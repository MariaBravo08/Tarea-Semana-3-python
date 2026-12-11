# Tarea Semana 3: Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

**Estudiante:** María Yasmina Bravo Cevallos

## Descripción de los programas

Este repositorio presenta la resolución del mismo problema —registrar y mostrar los datos básicos de una mascota (**nombre**, **especie** y **edad**)— utilizando dos enfoques en Python:

- **Programación Tradicional (`programacion_tradicional/tradicional.py`):** Solicita los datos por teclado y muestra la información organizada mediante variables y funciones, sin utilizar clases ni objetos.
- **Programación Orientada a Objetos (`programacion_poo/mascota.py` y `programacion_poo/main.py`):** Implementa la clase `Mascota` con los atributos `nombre`, `especie` y `edad` y los métodos `mostrar_informacion()` y `hacer_sonido()`, creando al menos dos objetos desde `main.py` y ejecutando sus métodos.

## Reflexión sobre las diferencias entre ambos enfoques

En la **Programación Tradicional**, las funciones y los datos van por separado, lo cual es rápido y sencillo para programas pequeños, pero requiere pasar y manejar datos entre funciones conforme crece el proyecto. En la **Programación Orientada a Objetos**, los datos (atributos) y las acciones (métodos) se agrupan dentro de una clase (`Mascota`), permitiendo crear varios objetos con su propia información y dividir mejor el código en distintos archivos (`mascota.py` y `main.py`).