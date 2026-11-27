# Brahim Hanaoui Karbab - T0501 Aplicación de películas

import sys
from PySide6.QtWidgets import QApplication
from modelo import mi_modelo
from vista import mi_vista
from vistaForm import mi_vista_form
from controlador import mi_controlador


if __name__ == "__main__":
    app = QApplication(sys.argv)

    modelo = mi_modelo()
    vista = mi_vista()
    vista_form = mi_vista_form()
    controlador = mi_controlador(modelo, vista, vista_form)

    vista.show()

    sys.exit(app.exec())