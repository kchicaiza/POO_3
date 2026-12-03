import sys
from pathlib import Path
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox
from PyQt6.uic import loadUi

# Carpeta donde está este archivo .py (y el .ui, y el logo)
CARPETA = Path(__file__).resolve().parent


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(CARPETA / "ventana.ui"), self)
        # Conectar los botones
        self.btn_guardar.clicked.connect(self.mostrarMensaje)
        self.cbx_estado_civil.addItems(["Seleccionar", "Soltero", "Casado", "Divorciado", "Enamorado"])
        


    def mostrarMensaje(self):
        qmsg = QMessageBox()
        qmsg.setWindowTitle("Mensaje")
        nombre = self.txt_nombre.text()
        apellido = self.txt_apellido.text()
        cedula = self.txt_cedula.text()
        celular = self.txt_celular.text()
        direccion = self.txt_direccion.toPlainText()
        estado_civil = self.cbx_estado_civil.currentText()
        if self.rb_masculino.isChecked():
            genero = "Masculino"
        elif self.rb_femenino.isChecked():
            genero = "Femenino" 
        else:
            genero = ""
        mensaje = f"Nombre: {nombre}\nApellido: {apellido}\nCédula: {cedula}\nCelular: {celular}\nDirección: {direccion}\nEstado Civil: {estado_civil}\nGénero: {genero}"
        qmsg.setText(mensaje)
        qmsg.exec()

    def limpiarcampos(self):
        self.txt_nombre.clear()
        self.txt_apellido.clear()
        self.txt_cedula.clear()
        self.txt_celular.clear()
        self.txt_direccion.clear()
        self.cbx_estado_civil.setCurrentIndex(0)
        self.rb_masculino.setChecked(False)
        self.rb_femenino.setChecked(False)


app = QApplication(sys.argv)
ventana_principal = VentanaPrincipal()
ventana_principal.show()
sys.exit(app.exec())