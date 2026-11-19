# Brahim Hanaoui Karbab - T0501 Aplicación de películas


from PySide6.QtGui import QFont
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QWidget, QLabel, QFormLayout, QLineEdit)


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
        self.input_nombre = QLineEdit("Nombre")
        self.input_anio = QLineEdit("Año")
        self.input_director = QLineEdit("Director")
        self.input_genero = QLineEdit("Género")
        self.input_sinopsis = QLineEdit("Sinopsis")


        # Layout principal
        layout_principal = QFormLayout()
        layout_principal.addRow(QLabel("Nombre"), self.input_nombre)
        layout_principal.addRow(QLabel("Año de creación"), self.input_anio)
        layout_principal.addRow(QLabel("Director"), self.input_director)
        layout_principal.addRow(QLabel("Género"), self.input_genero)
        layout_principal.addRow(QLabel("Descripción"), self.input_sinopsis)

        self.setLayout(layout_principal)

