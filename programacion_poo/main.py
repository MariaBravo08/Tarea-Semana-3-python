# Módulo main.py
# Crea al menos dos objetos de la clase Mascota y ejecuta sus métodos.

from mascota import Mascota


def main():
    """Crea dos mascotas y muestra su información y sonido."""
    mascota1 = Mascota(nombre="Max", especie="Perro", edad=3)
    mascota2 = Mascota(nombre="Luna", especie="Gato", edad=2)

    mascotas = [mascota1, mascota2]

    print("=== Gestión de Mascotas (Programación Orientada a Objetos) ===\n")
    for i, mascota in enumerate(mascotas, start=1):
        print(f"--- Mascota #{i} ---")
        mascota.mostrar_informacion()
        mascota.hacer_sonido()
        print()


if __name__ == "__main__":
    main()