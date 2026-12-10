
def generar_reportes():
    codigo = input("Código del equipo: ")
    nombre = input("Nombre del equipo: ")
    estado = input("Estado: ")
    ubicacion = input("Ubicación: ")

    return codigo, nombre, estado, ubicacion


reporte = generar_reportes()

print("--- EXPORTAR REPORTE ---")
print("1. PDF")
print("2. Excel")

opcion = input("Seleccione el formato: ")

if opcion == "1":
    print("Reporte exportado en PDF")
elif opcion == "2":
    print("Reporte exportado en Excel")
else:
    print("Opción incorrecta")
