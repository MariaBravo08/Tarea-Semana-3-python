# Módulo mascota.py
# Define la clase Mascota con sus atributos y métodos.


class Mascota:
    """Representa una mascota con nombre, especie y edad."""

    def __init__(self, nombre, especie, edad):
        """Inicializa los atributos básicos de la mascota."""
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos de la mascota en pantalla."""
        etiqueta_edad = "año" if self.edad == 1 else "años"
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} {etiqueta_edad}")

    def hacer_sonido(self):
        """Muestra el sonido según la especie de la mascota."""
        sonidos = {
            "perro": "¡Guau, guau!",
            "gato": "¡Miau!",
            "ave": "¡Pío, pío!",
            "pájaro": "¡Pío, pío!",
            "vaca": "¡Muuu!",
            "cerdo": "¡Oink, oink!",
        }
        sonido = sonidos.get(self.especie.strip().lower(), "¡Sonido de mascota!")
        print(f"Sonido : {self.nombre} dice {sonido}")