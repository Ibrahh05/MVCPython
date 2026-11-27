# Brahim Hanaoui Karbab - T0501 Aplicación de películas

from PySide6.QtGui import QFont
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QListView, QPushButton, QLabel
)


class mi_vista(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Listado de películas")
        self.resize(450, 350)

        self.label_peliculas = QLabel("Gestión de películas")
        fuente = QFont()
        fuente.setPixelSize(24)
        self.label_peliculas.setFont(fuente)
        self.label_peliculas.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.lista_peliculas = QListView()
        self.lista_peliculas.setEditTriggers(QListView.EditTrigger.NoEditTriggers)

        self.btn_agregar = QPushButton("Crear película")
        self.btn_eliminar = QPushButton("Eliminar película")
        self.btn_salir = QPushButton("Salir app")

        layout_principal = QVBoxLayout()
        layout_principal.addWidget(self.label_peliculas)
        layout_principal.addWidget(self.lista_peliculas)

        layout_botones = QHBoxLayout()
        layout_botones.addWidget(self.btn_agregar)
        layout_botones.addWidget(self.btn_eliminar)
        layout_botones.addWidget(self.btn_salir)

        layout_principal.addLayout(layout_botones)
        self.setLayout(layout_principal)

    def actualizar_lista(self, modelo):
        self.lista_peliculas.setModel(modelo)

    def obtener_indice_seleccionado(self):
        return self.lista_peliculas.currentIndex().row()

    def conectar_crear(self, callback):
        self.btn_agregar.clicked.connect(callback)

    def conectar_eliminar(self, callback):
        self.btn_eliminar.clicked.connect(callback)

    def conectar_salir(self, callback):
        self.btn_salir.clicked.connect(callback)

    def conectar_doble_clic(self, callback):
        self.lista_peliculas.doubleClicked.connect(callback)