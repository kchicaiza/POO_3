
from estudiante import *
from docente import *

estudiantes = [
    Estudiante("Kevin", "Chicaiza", "0106907009", "0987949133", "kevin@gmail.com", 22, "Yanaturo", "Desarrollo de Software", [9, 8, 7, 8, 8]),
    Estudiante("Mario", "Valdiviezo", "0104567981", "0987949133", "mario@gmail.com", 20, "Miraflores", "Desarrollo de Software", [10, 9, 7, 7, 8]),
    Estudiante("Pedro", "Buñay", "0151543419", "0987949133", "pedro@gmail.com", 22, "Ricaurte", "Desarrollo de Software", [10, 9, 9, 9, 8]),
    Estudiante("Steven", "Ortiz", "0198456732", "0987949133", "steven@gmail.com", 24, "Miraflores", "Desarrollo de Software", [9, 8, 8, 8, 8]),
    Estudiante("Pablo", "Alvarado", "0134521789", "0987949133", "pablo@gmail.com", 21, "Don Bosco", "Desarrollo de Software", [9, 8, 9, 8, 8])
]

docentes = [
    Docente("Veronica", "Segarra", "0104576934632", "0987949133", "veronica@gmail.com", 35, "Llacao", "Base de Datos 2", 6),
    Docente("Veronica", "Chimbo", "0104576934632", "0987949133", "veronicac@gmail.com", 35, "Av. Americas", "POO 2", 7),
    Docente("Carmen", "Tacuri", "0104576934632", "0987949133", "carmen@gmail.com", 35, "Av. Primero de Mayo", "Desarrollo Web 1", 7),
    Docente("Diana", "Romero", "0104576934632", "0987949133", "diana@gmail.com", 35, "", "Estadistica", 4),
    Docente("Iliana", "Tinoco", "0104576934632", "0987949133", "iliana@gmail.com", 35, "", "Expresion Oral y Escrita", 1)
]

print("ESTUDIANTES")

for estudiante in estudiantes:
    print(estudiante.validar_edad())
    print(estudiante)

print("\nDOCENTES")

for docente in docentes:
    docente.calcular_salario()
    print(docente.validar_edad())
    print(docente)
