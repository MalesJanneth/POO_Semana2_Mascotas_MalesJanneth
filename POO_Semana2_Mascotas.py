class Mascotas:

    def __init__(self, nombre, edad, especie):
        self.nombre  = nombre 
        self.edad = edad
        self.especie = especie

    def mostrar_informacion(self):
        print("Nombre: ", self.nombre)
        print("Edad: ", self.edad)
        print("Especie: ", self.especie)

    def hacer_sonido(self):
        if self.especie == "Perro":
            print(self.nombre, "dice: guau guau")
        elif self.especie == "Gato":
            print(self.nombre, "dice: miau miau")
        else:
            print(self.nombre, "Sonido diferente")

# -------------------------
# OBJETOS (FUERA DE LA CLASE)
# -------------------------
Mascota1 = Mascotas("Duque", 2, "Perro")
Mascota2 = Mascotas("Grisly", 1, "Gato")

print("=== Mascota 1 ===")
Mascota1.mostrar_informacion()
Mascota1.hacer_sonido()
    
print("\n=== Mascota 2 ===")
Mascota2.mostrar_informacion()
Mascota2.hacer_sonido()