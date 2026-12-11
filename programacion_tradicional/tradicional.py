# Programa 1: Programación Tradicional
# Registra y muestra los datos básicos de una mascota usando variables y funciones.


def registrar_mascota():
    """Solicita nombre, especie y edad por teclado y devuelve los datos."""
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota (ej. Perro, Gato): ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota (en años): ").strip())
            if edad < 0:
                print("La edad no puede ser negativa. Intente nuevamente.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Ingrese un número entero para la edad.")

    return {
        "nombre": nombre,
        "especie": especie,
        "edad": edad,
    }


def mostrar_informacion(mascota):
    """Muestra la información de la mascota de forma organizada."""
    print("\n--- Información de la Mascota (Programación Tradicional) ---")
    print(f"Nombre : {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad   : {mascota['edad']} {'año' if mascota['edad'] == 1 else 'años'}")
    print("------------------------------------------------------------\n")


def main():
    """Función principal del programa tradicional."""
    datos_mascota = registrar_mascota()
    mostrar_informacion(datos_mascota)


if __name__ == "__main__":
    main()