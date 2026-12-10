
def asignar_equipos():
    codigo = input("Código del equipo: ")
    responsable = input("Nombre del responsable: ")
    ubicacion = input("Ubicación: ")
    fecha = input("Fecha de asignación: ")

    return codigo, responsable, ubicacion, fecha


asignacion = asignar_equipos()

print("--- EQUIPO ASIGNADO ---")
print("Código:", asignacion[0])
print("Responsable:", asignacion[1])
print("Ubicación:", asignacion[2])
print("Fecha:", asignacion[3])
