from models.mascota import Mascota


class ServiceMascotas:
    def saludando(self):
        return "Saludo desde el servicio mascotas"

    def getMascota(self):
        mascota = Mascota()
        mascota.nombre = "Sprite"
        mascota.raza = "Canne Corso"
        return mascota

    def getMuchasMascotas(self):
        listamascotas = []
        gato = Mascota()
        gato.nombre = "Gato"
        gato.raza = "Con Botas"
        listamascotas.append(gato)
        sirulo = Mascota()
        sirulo.nombre = "Sirulo"
        sirulo.raza = "De Rio"
        listamascotas.append(sirulo)
        return listamascotas