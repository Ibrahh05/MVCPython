# Brahim Hanaoui Karbab - T0501 Aplicación de películas

from PySide6.QtCore import QStringListModel

class mi_modelo:

    def __init__(self):
        self.__peliculas = [
            {
                "nombre": "El padrino",
                "anio": "1972",
                "director": "Francis Ford Coppola",
                "genero": "Drama",
                "sinopsis": "La familia Corleone y la lucha de poder en la mafia.",
            },
            {
                "nombre": "Interestelar",
                "anio": "2014",
                "director": "Christopher Nolan",
                "genero": "Ciencia ficción",
                "sinopsis": "Un viaje espacial a través de un agujero de gusano.",
            },
            {
                "nombre": "Pulp Fiction",
                "anio": "1994",
                "director": "Quentin Tarantino",
                "genero": "Crimen",
                "sinopsis": "Historias entrelazadas de criminales en Los Ángeles.",
            },
            {
                "nombre": "Cadena perpetua",
                "anio": "1994",
                "director": "Frank Darabont",
                "genero": "Drama",
                "sinopsis": "La amistad de dos presos en una cárcel de máxima seguridad.",
            },
            {
                "nombre": "Origen",
                "anio": "2010",
                "director": "Christopher Nolan",
                "genero": "Ciencia ficción",
                "sinopsis": "Un ladrón que roba secretos mediante el arte de los sueños.",
            },
        ]

    def obtener_modelo(self):
        """Devuelve el modelo que utilizará QListView."""
        nombre = []
        for p in self.__peliculas:
            nombre = p["nombre"]
        return QStringListModel(nombre)

    def obtener_peliculas(self):
        return self.__peliculas.copy()

    def agregar_pelicula(self, nombre):
        nombre = nombre.strip()

        if not nombre:
            return False

        self.__peliculas.append(nombre)
        return True

    def modificar_pelicula(self, indice, nuevo_nombre):
        nuevo_nombre = nuevo_nombre.strip()

        if not nuevo_nombre:
            return False

        if 0 <= indice < len(self.__peliculas):
            self.__peliculas[indice] = nuevo_nombre
            return True

        return False

    def eliminar_pelicula(self, indice):
        if 0 <= indice < len(self.__peliculas):
            del self.__peliculas[indice]
            return True

        return False
