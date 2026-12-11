from src.registrar_equipos import registrar_equipos

equipo = registrar_equipos()

print("--- EQUIPO REGISTRADO ---")
print("Código:", equipo[0])
print("Marca:", equipo[1])
print("Modelo:", equipo[2])
print("Serie:", equipo[3])

# 2. 

from src.consultar_equipos import consultar_equipos

equipo = consultar_equipos()

print("--- CONSULTA DE EQUIPO ---")
print("Código:", equipo[0])
print("Marca:", equipo[1])
print("Modelo:", equipo[2])
print("Ubicación:", equipo[3])

# 3. 

from src.asignar_equipos import asignar_equipos

asignacion = asignar_equipos()

print("--- EQUIPO ASIGNADO ---")
print("Código:", asignacion[0])
print("Responsable:", asignacion[1])
print("Ubicación:", asignacion[2])
print("Fecha:", asignacion[3])

# 4. 

from src.consultar_historial_asignaciones import consultar_historial_asignaciones

asignacion = consultar_historial_asignaciones()

print("--- HISTORIAL DE ASIGNACIONES ---")
print("Código:", asignacion[0])
print("Responsable:", asignacion[1])
print("Ubicación:", asignacion[2])
print("Fecha:", asignacion[3])

# 5. 

from src.registrar_incidencias import registrar_incidencias


incidencia = registrar_incidencias()

print("--- INCIDENCIA REGISTRADA ---")
print("Código:", incidencia[0])
print("Descripción:", incidencia[1])
print("Fecha:", incidencia[2])
print("Estado:", incidencia[3])

# 6.

from src.consultar_incidencias import consultar_incidencias

incidencia = consultar_incidencias()

print("--- CONSULTA DE INCIDENCIA ---")
print("Código:", incidencia[0])
print("Descripción:", incidencia[1])
print("Fecha:", incidencia[2])
print("Estado:", incidencia[3])

# 7.

from src.actualizar_estado_equipos import actualizar_estado_equipos

equipo = actualizar_estado_equipos()

print("--- ESTADO ACTUALIZADO ---")
print("Código:", equipo[0])
print("Nuevo estado:", equipo[1])

# 8. 

from src.registrar_mantenimiento import registrar_mantenimiento

mantenimiento = registrar_mantenimiento()

print("--- MANTENIMIENTO REGISTRADO ---")
print("Código:", mantenimiento[0])
print("Tipo:", mantenimiento[1])
print("Fecha:", mantenimiento[2])
print("Descripción:", mantenimiento[3])

# 9. 

from src.generar_reportes import generar_reportes

reporte = generar_reportes()

print("--- REPORTE DEL EQUIPO ---")
print("Código:", reporte[0])
print("Equipo:", reporte[1])
print("Estado:", reporte[2])
print("Ubicación:", reporte[3])

# 10. 

from src.exportar_reportes import exportar_reportes

reporte = exportar_reportes()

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

# 11. 

from src.configurar_horario_reportes import configurar_horario_reportes

horario = configurar_horario_reportes()

print("--- HORARIO DE REPORTES ---")
print("Fecha:", horario[0])
print("Hora:", horario[1])
print("Frecuencia:", horario[2])

# 12. 

from src.consultar_historial_respaldo import consultar_historial_respaldo

respaldo = consultar_historial_respaldo()

print("--- HISTORIAL DE RESPALDOS ---")
print("Fecha:", respaldo[0])
print("Hora:", respaldo[1])
print("Archivo:", respaldo[2])
print("Estado:", respaldo[3])