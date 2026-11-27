# Brahim Hanaoui Karbab - T0501 Aplicación de películas

from PySide6.QtCore import QStringListModel


class mi_modelo:

    def __init__(self):
        self.__peliculas = [
            {
                "nombre": "El padrino",
                "anio": 1972,
                "director": "Francis Ford Coppola",
                "genero": "Drama",
                "sinopsis": "La familia Corleone y la lucha de poder en la mafia.",
            },
            {
                "nombre": "Interestelar",
                "anio": 2014,
                "director": "Christopher Nolan",
                "genero": "Ciencia ficción",
                "sinopsis": "Un viaje espacial a través de un agujero de gusano.",
            },
            {
                "nombre": "Pulp Fiction",
                "anio": 1994,
                "director": "Quentin Tarantino",
                "genero": "Crimen",
                "sinopsis": "Historias entrelazadas de criminales en Los Ángeles.",
            },
            {
                "nombre": "Cadena perpetua",
                "anio": 1994,
                "director": "Frank Darabont",
                "genero": "Drama",
                "sinopsis": "La amistad de dos presos en una cárcel de máxima seguridad.",
            },
            {
                "nombre": "Origen",
                "anio": 2010,
                "director": "Christopher Nolan",
                "genero": "Ciencia ficción",
                "sinopsis": "Un ladrón que roba secretos mediante el arte de los sueños.",
            },
        ]

    def obtener_modelo(self):

        nombres = [p["nombre"] for p in self.__peliculas]
        return QStringListModel(nombres)

    def obtener_peliculas(self):
        return self.__peliculas.copy()

    def obtener_pelicula(self, indice):
        if 0 <= indice < len(self.__peliculas):
            return self.__peliculas[indice].copy()
        return None

    def agregar_pelicula(self, nombre, anio, director, genero, sinopsis):
        nombre = nombre.strip()
        anio = str(anio).strip()
        director = director.strip()
        genero = genero.strip()
        sinopsis = sinopsis.strip()

        if not nombre or not anio.isdigit() or not director or not genero:
            return False

        pelicula = {
            "nombre": nombre,
            "anio": int(anio),
            "director": director,
            "genero": genero,
            "sinopsis": sinopsis,
        }
        self.__peliculas.append(pelicula)
        return True

    def modificar_pelicula(self, indice, nuevo_nombre, anio, director, genero, sinopsis):
        nombre = nuevo_nombre.strip()
        anio = str(anio).strip()
        director = director.strip()
        genero = genero.strip()
        sinopsis = sinopsis.strip()

        if not nombre or not anio.isdigit() or not director or not genero:
            return False

        if 0 <= indice < len(self.__peliculas):
            self.__peliculas[indice] = {
                "nombre": nombre,
                "anio": int(anio),
                "director": director,
                "genero": genero,
                "sinopsis": sinopsis,
            }
            return True

        return False

    def eliminar_pelicula(self, indice):
        if 0 <= indice < len(self.__peliculas):
            del self.__peliculas[indice]
            return True

        return False