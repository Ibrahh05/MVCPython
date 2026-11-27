# Brahim Hanaoui Karbab - T0501 Aplicación de películas


from PySide6.QtGui import QFont
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QWidget, QLabel, QFormLayout, QLineEdit, QComboBox, QPlainTextEdit, QPushButton)


class mi_vista_form(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Nueva películas")
        self.resize(450, 350)

        # Lista de películas
        self.label_peliculas = QLabel("Nueva película")
        fuente = QFont()
        fuente.setPixelSize(24)
        self.label_peliculas.setFont(fuente)
        self.label_peliculas.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Imputs
        self.input_nombre = QLineEdit()
        self.input_nombre.setPlaceholderText("Nombre")
        self.input_anio = QLineEdit()
        self.input_anio.setPlaceholderText("Año")
        self.input_director = QLineEdit()
        self.input_director.setPlaceholderText("Director")
        self.input_genero = QComboBox()
        self.input_genero.addItems(["Acción", "Ciencia ficción",
                                    "Comedia", "Crimen", "Drama",
                                    "Fantasía", "Terror"
        ])
        self.input_genero.setPlaceholderText("Fantasía")
        self.input_sinopsis = QPlainTextEdit()
        self.input_sinopsis.setPlaceholderText("Sinopsis")

        self.btn_aniadir_modificar = QPushButton("Añadir")


        # Layout principal
        layout_principal = QFormLayout()
        layout_principal.addRow(self.label_peliculas)
        layout_principal.addRow(QLabel("Nombre"), self.input_nombre)
        layout_principal.addRow(QLabel("Año de creación"), self.input_anio)
        layout_principal.addRow(QLabel("Director"), self.input_director)
        layout_principal.addRow(QLabel("Género"), self.input_genero)
        layout_principal.addRow(QLabel("Descripción"), self.input_sinopsis)

        layout_principal.addRow(self.btn_aniadir_modificar)


        self.setLayout(layout_principal)

    def preparar_nueva(self):

        self.setWindowTitle("Nueva película")
        self.label_peliculas.setText("Nueva película")
        self.btn_aniadir_modificar.setText("Añadir")

        self.input_nombre.clear()
        self.input_anio.clear()
        self.input_director.clear()
        self.input_genero.setCurrentIndex(0)
        self.input_sinopsis.clear()


    def editar_pelicula(self, pelicula):
        self.setWindowTitle("Modificar película")
        self.label_peliculas.setText("Modificar película")
        self.btn_aniadir_modificar.setText("Modificar")
        nombre = str(pelicula.get("nombre"))
        anio = str(pelicula.get("anio"))
        director = str(pelicula.get("director"))
        genero = str(pelicula.get("genero"))
        sinopsis = str(pelicula.get("sinopsis"))

        self.input_nombre.setText(nombre)
        self.input_anio.setText(anio)
        self.input_director.setText(director)
        self.input_genero.setCurrentText(genero)
        self.input_sinopsis.setPlainText(sinopsis)

    def obtener_datos(self):
        return {
            "nombre": self.input_nombre.text(),
            "anio": self.input_anio.text(),
            "director": self.input_director.text(),
            "genero": self.input_genero.currentText(),
            "sinopsis": self.input_sinopsis.toPlainText()
        }
    def conectar(self,callback):
        self.btn_aniadir_modificar.clicked.connect(callback)


