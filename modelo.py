# Brahim Hanaoui Karbab - T0501 Aplicación de películas


from PySide6.QtCore import QStringListModel


class mi_modelo:

    def __init__(self):
        self.__peliculas = [
            {
                "nombre": "El padrino",
                "director": "Francis Ford Coppola",
                "genero": "Drama",
                "sinopsis": "La familia Corleone y la lucha de poder en la mafia.",
            },
            {
                "nombre": "Interestelar",
                "director": "Christopher Nolan",
                "genero": "Ciencia ficción",
                "sinopsis": "Un viaje espacial a través de un agujero de gusano.",
            },
            {
                "nombre": "Pulp Fiction",
                "director": "Quentin Tarantino",
                "genero": "Crimen",
                "sinopsis": "Historias entrelazadas de criminales en Los Ángeles.",
            },
            {
                "nombre": "Cadena perpetua",
                "director": "Frank Darabont",
                "genero": "Drama",
                "sinopsis": "La amistad de dos presos en una cárcel de máxima seguridad.",
            },
            {
                "nombre": "Origen",
                "director": "Christopher Nolan",
                "genero": "Ciencia ficción",
                "sinopsis": "Un ladrón que roba secretos mediante el arte de los sueños.",
            },
        ]

    def obtener_modelo(self):
        """Devuelve el modelo que utilizará QListView."""
        nombre = []
        for p in self.__peliculas:
        return QStringListModel(nombre)

    def obtener_peliculas(self):
        return self.__peliculas.copy()

        nombre = nombre.strip()
        anio = str(anio).strip()
        director = director.strip()
        genero = genero.strip()
        sinopsis = sinopsis.strip()

        if not nombre:
            return False
        return True


            return False

        if 0 <= indice < len(self.__peliculas):
            return True

        return False

    def eliminar_pelicula(self, indice):
        if 0 <= indice < len(self.__peliculas):
            del self.__peliculas[indice]
            return True

        return False
