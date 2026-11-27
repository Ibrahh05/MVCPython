# Brahim Hanaoui Karbab - T0501 Aplicación de películas


from PySide6.QtGui import QFont
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout,
                               QListView, QPushButton, QLabel)


class mi_vista(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Listado de películas")
        self.resize(450, 350)

        # Lista de películas
        self.lista_peliculas = QListView()
        self.label_peliculas = QLabel("Gestión de películas")
        fuente = QFont()
        fuente.setPixelSize(24)
        self.label_peliculas.setFont(fuente)
        self.label_peliculas.setAlignment(Qt.AlignmentFlag.AlignCenter)
        # Botones
        self.btn_agregar = QPushButton("Crear película")
        self.btn_salir = QPushButton("Salir app")
        self.btn_eliminar = QPushButton("Eliminar película")

        # Layout principal
        layout_principal = QVBoxLayout()

        layout_principal.addWidget(self.label_peliculas)
        layout_principal.addWidget(self.lista_peliculas)

        # Layout de botones
        layout_botones = QHBoxLayout()

        layout_botones.addWidget(self.btn_agregar)
        layout_botones.addWidget(self.btn_eliminar)
        layout_botones.addWidget(self.btn_salir)


        layout_principal.addLayout(layout_botones)

        self.setLayout(layout_principal)

