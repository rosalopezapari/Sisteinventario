
def consultar_historial_asignaciones():
    codigo = input("Código del equipo: ")
    responsable = input("Nombre del responsable: ")
    ubicacion = input("Ubicación: ")
    fecha = input("Fecha de asignación: ")

    return codigo, responsable, ubicacion, fecha


asignacion = consultar_historial_asignaciones()

print("--- HISTORIAL DE ASIGNACIONES ---")
print("Código:", asignacion[0])
print("Responsable:", asignacion[1])
print("Ubicación:", asignacion[2])
print("Fecha:", asignacion[3])
