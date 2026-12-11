
def configurar_horario_reportes():
    print("""
    =========================================
    ==== CONFIGURAR HORARIO DE RERPORTES ====
    =========================================""")
    fecha = input("Fecha del reporte: ")
    hora = input("Hora del reporte: ")
    frecuencia = input("Frecuencia (diario/semanal): ")

    return fecha, hora, frecuencia


