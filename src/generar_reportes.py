
def generar_reportes():
    codigo = input("Código del equipo: ")
    nombre = input("Nombre del equipo: ")
    estado = input("Estado del equipo: ")
    ubicacion = input("Ubicación: ")

    return codigo, nombre, estado, ubicacion


reporte = generar_reportes()

print("--- REPORTE DEL EQUIPO ---")
print("Código:", reporte[0])
print("Equipo:", reporte[1])
print("Estado:", reporte[2])
print("Ubicación:", reporte[3])
