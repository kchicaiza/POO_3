import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QLineEdit, QTextEdit, QComboBox, QCheckBox,
                             QRadioButton, QPushButton, QTableWidget,
                             QTableWidgetItem, QMessageBox,
                             QVBoxLayout, QHBoxLayout, QFormLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("SISTEMA DE REGISTRO DE SOCIOS")
ventana.resize(750, 650)  

contenedor = QWidget()
columna = QVBoxLayout()
formulario = QFormLayout()
lgenero = QHBoxLayout()
lhorizontal = QHBoxLayout()
lbl_titulo = QLabel("REGISTRO DE SOCIOS") 
columna.addWidget(lbl_titulo)   
txt_cedula = QLineEdit()
txt_nombre = QLineEdit()
txt_direccion = QTextEdit()
cbx_tipo_cuenta = QComboBox()
rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
lgenero.addWidget(rb_masculino)
lgenero.addWidget(rb_femenino)
cbx_acepto_terminos = QCheckBox("Acepto los términos y condiciones")
btn_guardar = QPushButton("Guardar socio")
btn_limpiar = QPushButton("Limpiar formulario")
tabla = QTableWidget(0, 6)
txt_telefono = QLineEdit()    
txt_cedula.setPlaceholderText("Ingrese la cédula")
txt_nombre.setPlaceholderText("Ingrese el nombre")
txt_direccion.setPlaceholderText("Ingrese la dirección")
txt_telefono.setPlaceholderText("Ingrese el teléfono")
txt_direccion.setMaximumHeight(60)
cbx_tipo_cuenta.addItems(["Seleccionar", "Ahorros", "Corriente"])
tabla.setHorizontalHeaderLabels(["Cédula", "Nombre", "Tipo de Cuenta", "Género", "Dirección", "Teléfono"])

def guardar_socio():
    if len(txt_cedula.text()) != 10 or not txt_cedula.text().isdigit():
        QMessageBox.warning(ventana, "Error de validación", "La cédula debe tener 10 dígitos.")
        return
    nombre = txt_nombre.text()
    cedula = txt_cedula.text()
    direccion = txt_direccion.toPlainText()
    telefono = txt_telefono.text()
    tipo_cuenta = cbx_tipo_cuenta.currentText()
    genero = "Masculino" if rb_masculino.isChecked() else "Femenino" if rb_femenino.isChecked() else ""
    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(cedula))
    tabla.setItem(fila, 1, QTableWidgetItem(nombre))
    tabla.setItem(fila, 2, QTableWidgetItem(tipo_cuenta))
    tabla.setItem(fila, 3, QTableWidgetItem(genero))
    tabla.setItem(fila, 4, QTableWidgetItem(direccion))
    tabla.setItem(fila, 5, QTableWidgetItem(telefono))
    QMessageBox.information(ventana, "Registro guardado", "El socio se ha registrado correctamente.")
    limpiar_formulario()

def limpiar_formulario():
    txt_cedula.clear()
    txt_nombre.clear()
    txt_direccion.clear()
    cbx_tipo_cuenta.setCurrentIndex(0)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    cbx_acepto_terminos.setChecked(False)
    txt_telefono.clear()
    
btn_guardar.clicked.connect(guardar_socio)
btn_limpiar.clicked.connect(limpiar_formulario)
formulario.addRow(QLabel("Cédula:"), txt_cedula)
formulario.addRow(QLabel("Nombre:"), txt_nombre)
formulario.addRow(QLabel("Dirección:"), txt_direccion)
formulario.addRow(QLabel("Tipo de Cuenta:"), cbx_tipo_cuenta)
formulario.addRow(QLabel("Género:"), lgenero)
columna.addLayout(formulario)
columna.addWidget(cbx_acepto_terminos)
columna.addLayout(lhorizontal)
lhorizontal.addWidget(btn_guardar)
lhorizontal.addWidget(btn_limpiar)
columna.addWidget(tabla)

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())


