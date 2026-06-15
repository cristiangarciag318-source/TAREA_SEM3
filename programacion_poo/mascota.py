# mascota.py
class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie.lower()
        self.edad = edad

    def mostrar_informacion(self):
        print(f"Mascota: {self.nombre:<12} | Especie: {self.especie.capitalize():<10} | Edad: {self.edad:<2} anios")
    def hacer_sonido(self):
        if "perro" in self.especie:
            sonido = "¡Guau! ¡Guau!"
        elif "gato" in self.especie:
            sonido = "¡Miau! ¡Miau!"
        elif "ave" in self.especie or "pajaro" in self.especie:
            sonido = "¡Pío! ¡Pío!"
        else:
            sonido = "¡Hace un sonido misterioso!"
        print(f"{self.nombre} dice: {sonido}")