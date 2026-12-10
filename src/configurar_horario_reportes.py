
def configurar_horario_reportes():
    fecha = input("Fecha del reporte: ")
    hora = input("Hora del reporte: ")
    frecuencia = input("Frecuencia (diario/semanal): ")

    return fecha, hora, frecuencia


horario = configurar_horario_reportes()

print("--- HORARIO DE REPORTES ---")
print("Fecha:", horario[0])
print("Hora:", horario[1])
print("Frecuencia:", horario[2])
