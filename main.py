
from src.registrar_equipos import registrar_equipos
from src.registrar_incidencias import registrar_incidencias
from src.registrar_mantenimiento import registrar_mantenimiento
from src.generar_reportes import generar_reportes
from src.consultar_incidencias import consultar_incidencias
from src.consultar_historial_respaldo import consultar_historial_respaldo
from src.consultar_historial_asignaciones import consultar_historial_asignaciones
from src.consultar_equipos import consultar_equipos
from src.configurar_horario_reportes import configurar_horario_reportes
from src.asignar_equipos import asignar_equipos
from src.actualizar_estado_equipos import actualizar_estado_equipos



print("===== SISTEMA DE INVENTARIO =====")
print("1. Registrar equipos")
print("2. Registrar incidencias")
print("3. Registrar mantenimiento")
print("4. Generar reportes")
print("5. Consultar incidencias")
print("6. Consultar historial de respaldo")
print("7. Consultar historial de asignaciones")
print("8. Consultar equipos")
print("9. Configurar horario de reportes")
print("10. Asignar equipos")
print("11. Actualizar estado de equipos")

opcion = input("Seleccione una opción: ")

if opcion == "1":
    registrar_equipos()
elif opcion == "2":
    registrar_incidencias()
elif opcion == "3":
    registrar_mantenimiento()
elif opcion == "4":
    generar_reportes()
elif opcion == "5":
    consultar_incidencias()
elif opcion == "6":
    consultar_historial_respaldo()
elif opcion == "7":
    consultar_historial_asignaciones()
elif opcion == "8":
    consultar_equipos()
elif opcion == "9":
    configurar_horario_reportes()
elif opcion == "10":
    asignar_equipos()
elif opcion == "11":
    actualizar_estado_equipos()
else:
    print("Opción incorrecta")
