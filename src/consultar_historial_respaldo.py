
def consultar_historial_respaldo():
    fecha = input("Fecha del respaldo: ")
    hora = input("Hora del respaldo: ")
    nombre = input("Nombre del archivo: ")
    estado = input("Estado del respaldo: ")

    return fecha, hora, nombre, estado


respaldo = consultar_historial_respaldo()

print("--- HISTORIAL DE RESPALDOS ---")
print("Fecha:", respaldo[0])
print("Hora:", respaldo[1])
print("Archivo:", respaldo[2])
print("Estado:", respaldo[3])
