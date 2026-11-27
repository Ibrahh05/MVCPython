# Brahim Hanaoui Karbab - T0501 Aplicación de películas

from PySide6.QtWidgets import QMessageBox


class mi_controlador:
    def __init__(self, modelo, vista, vista_form):
        self.modelo = modelo
        self.vista = vista
        self.vistaForm = vista_form
        self.indice_edicion = None

        self.vista.actualizar_lista(self.modelo.obtener_modelo())

        self.vista.conectar_crear(self.abrir_nueva_pelicula)
        self.vista.conectar_eliminar(self.eliminar_pelicula)
        self.vista.conectar_salir(self.salir_peliculas)
        self.vista.conectar_doble_clic(self.abrir_editar_pelicula)
        self.vistaForm.conectar_accion(self.guardar_pelicula)

    def abrir_nueva_pelicula(self):
        self.indice_edicion = None
        self.vistaForm.preparar_nueva()
        self.vistaForm.show()

    def abrir_editar_pelicula(self, index):
        fila = index.row()
        pelicula = self.modelo.obtener_pelicula(fila)
        if pelicula is None:
            return

        self.indice_edicion = fila
        self.vistaForm.editar_pelicula(pelicula)
        self.vistaForm.show()

    def guardar_pelicula(self):
        datos = self.vistaForm.obtener_datos()

        if self.indice_edicion is None:
            ok = self.modelo.agregar_pelicula(
                datos["nombre"],
                datos["anio"],
                datos["director"],
                datos["genero"],
                datos["sinopsis"],
            )
        else:
            ok = self.modelo.modificar_pelicula(
                self.indice_edicion,
                datos["nombre"],
                datos["anio"],
                datos["director"],
                datos["genero"],
                datos["sinopsis"],
            )

        if not ok:
            QMessageBox.warning(
                self.vistaForm,
                "Aviso",
                "Revisa los datos: nombre, director y género no pueden estar vacíos y el año debe ser numérico."
            )
            return

        self.vista.actualizar_lista(self.modelo.obtener_modelo())
        self.vistaForm.close()

    def eliminar_pelicula(self):
        indice = self.vista.obtener_indice_seleccionado()

        if indice < 0:
            QMessageBox.information(
                self.vista,
                "Información",
                "Selecciona una película para eliminar."
            )
            return

        if not self.modelo.eliminar_pelicula(indice):
            QMessageBox.warning(
                self.vista,
                "Aviso",
                "No se pudo eliminar la película."
            )
            return

        self.vista.actualizar_lista(self.modelo.obtener_modelo())

    def salir_peliculas(self):
        respuesta = QMessageBox.question(
            self.vista,
            "Cerrar programa",
            "¿Deseas salir?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if respuesta == QMessageBox.StandardButton.Yes:
            self.vistaForm.close()
            self.vista.close()