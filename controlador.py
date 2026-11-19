# Brahim Hanaoui Karbab - T0501 Aplicación de películas


from PySide6.QtWidgets import QMessageBox


class mi_controlador:
        self.modelo = modelo
        self.vista = vista
        self.vistaForm = vistaForm

        # Conectar el modelo con los datos del QListView
        self.vista.lista_peliculas.setModel(self.modelo.obtener_modelo())

        # Conectar los botones de la vista al controlador
        self.vista.btn_eliminar.clicked.connect(self.eliminar_pelicula)

    def agregar_pelicula(self):
                        "Aviso",
                        "El nombre de la película no puede estar vacío."
                             )

    def eliminar_pelicula(self):
        indice = self.vista.lista_peliculas.currentIndex().row()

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
        self.vista.lista_peliculas.setModel(self.modelo.obtener_modelo())

    def modificar_pelicula(self):
        indice = self.vista.lista_peliculas.currentIndex().row()
        nuevo_nombre = self.vista.input_peliculas.text()

        if indice < 0:
            QMessageBox.information(
                self.vista,
                "Información",
                "Selecciona una película para modificar."
            )
            return

        if not self.modelo.modificar_pelicula(
                    indice, nuevo_nombre
            ):
                QMessageBox.warning(
                    self.vista,
                    "Aviso",
                    "El nombre de la película no puede estar vacío."
                )

        self.vista.lista_peliculas.setModel(self.modelo.obtener_modelo())
