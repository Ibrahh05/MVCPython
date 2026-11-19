# Brahim Hanaoui Karbab - T0501 Aplicación de películas

from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout,
                               QListView, QPushButton, QLineEdit)

class mi_vista(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Listado de películas")
        self.resize(450, 350)

        # Lista de películas
        self.lista_peliculas = QListView()
        self.input_peliculas = QLineEdit()

        # Botones
        self.btn_agregar = QPushButton("Nueva película")
        self.btn_modificar = QPushButton("Modificar")
        self.btn_eliminar = QPushButton("Eliminar")

        # Layout principal
        layout_principal = QVBoxLayout()

        layout_principal.addWidget(self.input_peliculas)
        layout_principal.addWidget(self.lista_peliculas)

        # Layout de botones
        layout_botones = QHBoxLayout()

        layout_botones.addWidget(self.btn_agregar)
        layout_botones.addWidget(self.btn_modificar)
        layout_botones.addWidget(self.btn_eliminar)

        layout_principal.addLayout(layout_botones)

        self.setLayout(layout_principal)

