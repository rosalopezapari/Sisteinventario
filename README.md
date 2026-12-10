# **PROYECTO INFORMÁTICO: SISTINVENTARIO**

## Sistema de Control de Inventario y Activos Tecnológicos

### INTEGRANTES
* Jose Luis Ccahuay Llanto  
* Jaquelin Jurado Pariona  
* Rosa Lopez Apari  
* David Simon Vargas

# Contexto general del Proyecto

El área de soporte técnico de una entidad necesita una solución para controlar sus equipos de cómputo, componentes, asignaciones a laboratorios y reportes de mantenimiento.

### Situación

La información de los activos puede estar dispersa y ser difícil de actualizar o consultar.

### Necesidad

Centralizar el inventario, conocer la ubicación y responsable de cada equipo y registrar incidencias.

### Propuesta

Implementar SistInventario como aplicación web, con base de datos, reportes y respaldos.

El sistema busca mejorar la trazabilidad, el mantenimiento y la toma de decisiones sobre los activos tecnológicos.

# Objetivo y alcance

### Objetivo general

Desarrollar un sistema web que permita administrar de forma centralizada el ciclo de vida de los activos tecnológicos.

### Alcance funcional

Registro, consulta, asignación, incidencias, mantenimiento, bajas y reportes del inventario.

• Identificar qué debe hacer el sistema mediante requisitos funcionales.  
• Definir condiciones de calidad y operación mediante requisitos no funcionales.  
• Describir el comportamiento esperado con historias de usuario y criterios BDD.

# Requisitos identificados

### Requisitos funcionales (RF)

RF01 · Registro de activos tecnológicos  
RF02 · Asignación de activos  
RF03 · Registro de incidencias y daños  
RF04 · Mantenimiento y baja de equipos  
RF05 · Generación y exportación de reportes

### Requisitos no funcionales (RNF)

RNF01 · Respaldos automáticos diarios  
RNF02 · Aplicación web contenedorizada con Docker  
RNF03 · Código documentado y estándares de estilo

## RF01 | Registro de activos tecnológicos

### REQUISITO, HISTORIAS DE USUARIO Y CRITERIOS BDD

**Descripción: Registrar equipos con código patrimonial, marca, modelo, número de serie, tipo, estado, ubicación y fecha de registro.**

### Historia de usuario 1

`HU01`: Como técnico de soporte, quiero registrar equipos con sus características patrimoniales, para mantener actualizado el inventario.

### Historia de usuario 2

`HU02`: Como técnico de soporte, quiero consultar los equipos registrados, para conocer sus características y disponibilidad.

### CA01 · Registrar un equipo

Dado que el técnico ingresa al sistema  
Cuando completa los datos del equipo y selecciona Registrar  
Entonces el sistema guarda el equipo y muestra confirmación.

### CA02 · Validar código duplicado

Dado que ya existe un equipo con ese código patrimonial  
Cuando intenta registrar otro equipo con el mismo código  
Entonces el sistema rechaza el registro e informa la duplicidad.

**Capas involucradas: Frontend: formulario y listado · Backend: validación y registro · BD: Activo y relaciones**

## RF02 | Asignación de activos tecnológicos

### REQUISITO, HISTORIAS DE USUARIO Y CRITERIOS BDD

**Descripción: Asignar equipos a docentes, estudiantes o ambientes, manteniendo la cadena de responsabilidad y el historial.**

### Historia de usuario 1

`HU03`: Como técnico de soporte, quiero asignar equipos a personas o laboratorios, para identificar al responsable de cada activo.

### Historia de usuario 2

`HU04`: Como administrador, quiero consultar el historial de asignaciones, para identificar responsables anteriores y actuales.

### CA01 · Asignar equipo disponible

Dado que existe un equipo disponible  
Cuando el técnico registra al responsable y confirma  
Entonces el sistema guarda la asignación y cambia el estado a Asignado.

### CA02 · Evitar asignar equipo ocupado

Dado que el equipo ya está asignado  
Cuando intenta asignarlo a otra persona  
Entonces el sistema rechaza la operación e informa que no está disponible.

**Capas involucradas: Frontend: formulario e historial · Backend: reglas de asignación · BD: Asignacion y Responsable**

## RF03 | Registro de incidencias y daños

### REQUISITO, HISTORIAS DE USUARIO Y CRITERIOS BDD

**Descripción: Registrar fallas o daños de equipos y componentes de hardware, con descripción, fecha, técnico y estado de seguimiento.**

### Historia de usuario 1

`HU05:` Como técnico de soporte, quiero registrar incidencias, para mantener un historial de fallas y facilitar su atención.

### Historia de usuario 2

`HU06`: Como técnico de soporte, quiero consultar incidencias de cada equipo, para conocer problemas anteriores y dar seguimiento.

### CA01 · Registrar incidencia

Dado que existe un equipo registrado  
Cuando el técnico describe la falla y selecciona el componente afectado  
Entonces el sistema guarda la incidencia y genera seguimiento.

### CA02 · Validar descripción obligatoria

Dado que el técnico está en el formulario de incidencias  
Cuando intenta guardar sin descripción  
Entonces el sistema rechaza el registro y solicita completar el campo.

**Capas involucradas: Frontend: formulario y consulta · Backend: validación y seguimiento · BD: Incidencia y Componente**

## RF04 | Gestión de mantenimiento y baja

### REQUISITO, HISTORIAS DE USUARIO Y CRITERIOS BDD

**Descripción: Actualizar el estado a Disponible, Asignado, En mantenimiento o Baja según la condición y el resultado técnico.**

### Historia de usuario 1

`HU07`: Como técnico de soporte, quiero actualizar el estado de los equipos, para controlar los que requieren reparación o baja.

### Historia de usuario 2

`HU08`: Como técnico de soporte, quiero registrar los mantenimientos realizados, para conservar un historial de reparaciones.

### CA01 · Enviar a mantenimiento

Dado que existe una incidencia registrada  
Cuando el técnico determina que el equipo requiere reparación  
Entonces el sistema cambia el estado a En mantenimiento y guarda el cambio.

### CA02 · Registrar baja

Dado que el equipo presenta daños irreparables  
Cuando el técnico registra el motivo y confirma la baja  
Entonces el sistema cambia el estado a Baja y conserva el historial.

**Capas involucradas: Frontend: actualización de estado · Backend: reglas de mantenimiento · BD: Mantenimiento e historial**

## RF05 | Generación y exportación de reportes

### REQUISITO, HISTORIAS DE USUARIO Y CRITERIOS BDD

**Descripción: Generar reportes consolidados del inventario y exportarlos a PDF y hojas de cálculo.**

### Historia de usuario 1

`HU09`: Como administrador, quiero generar reportes del inventario, para conocer la cantidad y el estado de los activos.

### Historia de usuario 2

`HU10`: Como administrador, quiero exportar reportes en PDF y Excel, para compartir y presentar la información.

### CA01 · Generar reporte

Dado que existen equipos registrados  
Cuando el administrador solicita un reporte  
Entonces el sistema muestra el inventario actualizado y los datos de los equipos.

### CA02 · Exportar reporte

Dado que existe un reporte generado  
Cuando el administrador selecciona PDF o Excel  
Entonces el sistema genera el archivo y permite descargarlo.

**Capas involucradas: Frontend: filtros y descarga · Backend: consultas y archivos · BD: consulta consolidada**

## RNF01 | Respaldos automáticos diarios

### REQUISITO, HISTORIAS DE USUARIO Y CRITERIOS BDD

**Descripción: Realizar copias de seguridad automáticas de la base de datos diariamente, en un horario definido, y registrar el resultado.**

### Historia de usuario 1

`HU11`: Como administrador, quiero configurar el horario de los respaldos, para establecer cuándo proteger la información.

### Historia de usuario 2

`HU12`: Como administrador, quiero consultar el historial de respaldos, para verificar que se ejecuten correctamente.

### CA01 · Configurar horario

Dado que el administrador ingresa a la configuración  
Cuando establece la hora del respaldo diario y guarda  
Entonces el sistema almacena el horario y programa la ejecución.

### CA02 · Ejecutar respaldo

Dado que existe un horario configurado  
Cuando llega la hora programada  
Entonces el sistema genera una copia de seguridad y registra el resultado.

**Capas involucradas: Backend: programación y ejecución · BD: copia y almacenamiento · Frontend: configuración e historial**
## RNF02 | Aplicación web contenedorizada con Docker

### REQUISITO, HISTORIAS DE USUARIO Y CRITERIOS BDD
**Descripción: Ejecutar el sistema en contenedores Docker para facilitar instalación y despliegue en servidores locales o en la nube.**

### Historia de usuario 1

`HU13`: Como administrador de sistemas, quiero que la aplicación esté configurada con Docker, para facilitar su instalación y ejecución.

### Historia de usuario 2

`HU14`: Como administrador de sistemas, quiero una configuración de despliegue reutilizable, para instalar el sistema en otros servidores compatibles.

### CA01 · Iniciar contenedores

Dado que el servidor tiene Docker instalado  
Cuando se ejecutan los contenedores configurados  
Entonces los servicios inician correctamente y la aplicación queda accesible.

### CA02 · Verificar comunicación

Dado que los contenedores de Backend y Base de Datos están activos  
Cuando el Backend solicita información  
Entonces se conecta a la Base de Datos y permite operar la aplicación.

**Capas involucradas: Infraestructura: Docker y despliegue · Backend/BD: servicios contenedorizados · Frontend: acceso web**

## RNF03 | Código documentado y estándares de estilo

### REQUISITO, HISTORIAS DE USUARIO Y CRITERIOS BDD

**Descripción: Mantener el código organizado, documentado y con estándares de programación para facilitar mantenimiento y ampliaciones.**

### Historia de usuario 1

`HU15`: Como desarrollador, quiero que el código esté documentado, para comprender los módulos y facilitar modificaciones.

### Historia de usuario 2

`HU16`: Como desarrollador, quiero mantener una estructura y estilo uniformes, para facilitar el mantenimiento y la ampliación.

### CA01 · Verificar documentación

Dado que el desarrollador accede al proyecto  
Cuando revisa los archivos  
Entonces encuentra documentación de funciones principales y explicación de módulos.

### CA02 · Verificar estándares

Dado que existe código fuente desarrollado  
Cuando se realiza una revisión  
Entonces el código mantiene estructura organizada y nombres comprensibles.

**Capas involucradas: Frontend, Backend y BD: organización, documentación y convenciones de código**
# Arquitectura: Frontend, Backend y Base de Datos

### DISEÑO TÉCNICO

*13*

### FRONTEND

Interfaz que utiliza el usuario.  
• Formularios y listados  
• Búsquedas y panel principal  
• Consulta de asignaciones  
• Reportes y descargas  
**Tecnologías posibles: HTML, CSS, JavaScript y Bootstrap.**

### BACKEND

Lógica y reglas del sistema.  
• Validar información  
• Procesar asignaciones  
• Gestionar incidencias  
• Actualizar estados  
• Generar reportes y respaldos  

### BASE DE DATOS

Almacenamiento organizado.  
• Activos y componentes  
• Responsables y ubicaciones  
• Asignaciones  
• Incidencias y mantenimiento  
• Historiales 

**Flujo: el usuario interactúa con Frontend; Backend valida y procesa; Base de Datos almacena y devuelve información.**

# Modelo de interacción del usuario con SistInventario

Adaptación del esquema de la pizarra al proyecto de control de inventario y activos tecnológicos

Técnico de
soporte
   
1. Seleccionar operación  
Registrar activo, asignar equipo o reportar una incidencia

BASE DE
DATOS

2. Confirmación del sistema  
Muestra que la operación se guardó correctamente o informa un error


- **Historia de usuario (nota amarilla):**  
Como técnico de soporte, quiero registrar y consultar los activos tecnológicos, para mantener actualizado el inventario y conocer su ubicación y responsable.

- **Criterio de aceptación (nota celeste):** 
Dado que el técnico completa los datos obligatorios, cuando selecciona Registrar, entonces el sistema valida la información, la guarda en la base de datos y muestra una confirmación.

**Flujo: el usuario realiza una acción en la interfaz; el Backend valida y procesa; la Base de Datos almacena la información y el sistema devuelve una respuesta.**

## HU01 | Registrar equipos

### DIAGRAMA DE INTERACCIÓN · SISTINVENTARIO

**ADMINISTRADOR**

- ACCIÓN:
El administrador completa los datos del equipo y selecciona Registrar.

BASE DE
DATOS

1. RESPUESTA / REGISTRO EN BD
Se guarda el activo con código, marca, modelo, serie, tipo, estado y ubicación. El sistema confirma el registro.
1. HISTORIA DE USUARIO
Como técnico de soporte, quiero registrar equipos con sus características patrimoniales, para mantener actualizado el inventario.



**Flujo: Administrador → Acción del sistema → Base de datos.**

## HU02 | Consultar equipos

### DIAGRAMA DE INTERACCIÓN · SISTINVENTARIO

**ADMINISTRADOR**

- ACCIÓN
El administrador busca o filtra los equipos registrados.

BASE DE
DATOS
1. RESPUESTA / REGISTRO EN BD
La base de datos devuelve la lista de activos y sus datos actualizados.

2. HISTORIA DE USUARIO
Como técnico de soporte, quiero consultar los equipos registrados, para conocer sus características y disponibilidad.



**Flujo: Administrador → Acción del sistema → Base de datos.**
## HU03 | Asignar equipos

### DIAGRAMA DE INTERACCIÓN · SISTINVENTARIO

**ADMINISTRADOR**

- ACCIÓN
El administrador selecciona un equipo disponible y registra a quién o a qué ambiente se asigna.

BASE DE
DATOS

1. RESPUESTA / REGISTRO EN BD
Se registra la asignación y se actualiza el estado del equipo a Asignado.

2. HISTORIA DE USUARIO
Como técnico de soporte, quiero asignar equipos a personas o laboratorios, para identificar al responsable de cada activo.


**Flujo: Administrador → Acción del sistema → Base de datos.**

## HU04 | Consultar historial de asignaciones

### DIAGRAMA DE INTERACCIÓN · SISTINVENTARIO

**ADMINISTRADOR**

- ACCIÓN
El administrador consulta el historial de un activo.

BASE DE
DATOS

1. RESPUESTA / REGISTRO EN BD
Se muestran las asignaciones anteriores y actuales almacenadas.

2. HISTORIA DE USUARIO
Como administrador, quiero consultar el historial de asignaciones, para identificar responsables anteriores y actuales.


**Flujo: Administrador → Acción del sistema → Base de datos.**

## HU05 | Registrar incidencias

### DIAGRAMA DE INTERACCIÓN · SISTINVENTARIO

**ADMINISTRADOR**

### ACCIÓN
El administrador registra la falla, fecha y componente afectado.

BASE DE
DATOS

1. RESPUESTA / REGISTRO EN BD
Se almacena la incidencia vinculada al activo para su seguimiento.

2. HISTORIA DE USUARIO
Como técnico de soporte, quiero registrar incidencias, para mantener un historial de fallas y facilitar su atención.

**Flujo: Administrador → Acción del sistema → Base de datos.**

## HU06 | Consultar incidencias

### DIAGRAMA DE INTERACCIÓN · SISTINVENTARIO

**ADMINISTRADOR**

- ACCIÓN
El administrador selecciona un equipo y consulta sus incidencias.

BASE DE
DATOS

1. RESPUESTA / REGISTRO EN BD
La base de datos muestra el historial de fallas y su estado de seguimiento.

2. HISTORIA DE USUARIO
Como técnico de soporte, quiero consultar incidencias de cada equipo, para conocer problemas anteriores y dar seguimiento.

**Flujo: Administrador → Acción del sistema → Base de datos.**

## HU07 | Actualizar estado de equipos

### DIAGRAMA DE INTERACCIÓN · SISTINVENTARIO

**ADMINISTRADOR**

- ACCIÓN
El administrador cambia el estado del equipo según su condición.

BASE DE
DATOS

1. RESPUESTA / REGISTRO EN BD
Se actualiza y conserva el nuevo estado del activo.

2. HISTORIA DE USUARIO
Como técnico de soporte, quiero actualizar el estado de los equipos, para controlar los que requieren reparación o baja.

**Flujo: Administrador → Acción del sistema → Base de datos.**

## HU08 | Registrar mantenimiento

### DIAGRAMA DE INTERACCIÓN · SISTINVENTARIO

**ADMINISTRADOR**

- ACCIÓN
El administrador ingresa el mantenimiento realizado y sus detalles.

BASE DE
DATOS

1. RESPUESTA / REGISTRO EN BD
Se guarda el mantenimiento asociado al equipo y se conserva su historial.

2. HISTORIA DE USUARIO
Como técnico de soporte, quiero registrar los mantenimientos realizados, para conservar un historial de reparaciones.

**Flujo: Administrador → Acción del sistema → Base de datos.**

## HU09 | Generar reportes

### DIAGRAMA DE INTERACCIÓN · SISTINVENTARIO

**ADMINISTRADOR**

- ACCIÓN
El administrador solicita un reporte y aplica los filtros necesarios.

BASE DE
DATOS

1. RESPUESTA / REGISTRO EN BD
La base de datos proporciona los datos consolidados para mostrar el reporte.

2. HISTORIA DE USUARIO
Como administrador, quiero generar reportes del inventario, para conocer la cantidad y el estado de los activos.

**Flujo: Administrador → Acción del sistema → Base de datos.**

## HU10 | Exportar reportes

### DIAGRAMA DE INTERACCIÓN · SISTINVENTARIO

**ADMINISTRADOR**

- ACCIÓN
El administrador selecciona el formato PDF o Excel para exportar.

BASE DE
DATOS

1. RESPUESTA / REGISTRO EN BD
El sistema consulta la información y genera el archivo solicitado.

2. HISTORIA DE USUARIO
Como administrador, quiero exportar reportes en PDF y Excel, para compartir y presentar la información.

**Flujo: Administrador → Acción del sistema → Base de datos.**

## HU11 | Configurar horario de respaldos

### DIAGRAMA DE INTERACCIÓN · SISTINVENTARIO

**ADMINISTRADOR**

- ACCIÓN
El administrador establece la hora del respaldo diario y guarda la configuración.

BASE DE
DATOS

1. RESPUESTA / REGISTRO EN BD
Se almacena el horario configurado para programar el respaldo.

2. HISTORIA DE USUARIO
Como administrador, quiero configurar el horario de los respaldos, para establecer cuándo proteger la información.

**Flujo: Administrador → Acción del sistema → Base de datos.**

## HU12 | Consultar historial de respaldos

### DIAGRAMA DE INTERACCIÓN · SISTINVENTARIO

**ADMINISTRADOR**

- ACCIÓN
El administrador abre el historial de copias de seguridad.

BASE DE
DATOS

1. RESPUESTA / REGISTRO EN BD
Se muestran las fechas, horarios y resultados de los respaldos registrados.


2. HISTORIA DE USUARIO
Como administrador, quiero consultar el historial de respaldos, para verificar que se ejecuten correctamente.

**Flujo: Administrador → Acción del sistema → Base de datos.**

## HU13 | Configurar aplicación con Docker

### DIAGRAMA DE INTERACCIÓN · SISTINVENTARIO

**ADMINISTRADOR**

- ACCIÓN
El administrador inicia los servicios configurados en contenedores.

BASE DE
DATOS

1. RESPUESTA / REGISTRO EN BD
Se verifica la configuración y se conserva la información necesaria del despliegue.

2. HISTORIA DE USUARIO
Como administrador de sistemas, quiero que la aplicación esté configurada con Docker, para facilitar su instalación y ejecución.

**Flujo: Administrador → Acción del sistema → Base de datos.**

## HU14 | Reutilizar configuración de despliegue

### DIAGRAMA DE INTERACCIÓN · SISTINVENTARIO

**ADMINISTRADOR**

- ACCIÓN
El administrador utiliza la configuración para desplegar la aplicación en otro servidor compatible.

BASE DE
DATOS

1. RESPUESTA / REGISTRO EN BD
Se conserva la configuración del despliegue para su reutilización.

2. HISTORIA DE USUARIO
Como administrador de sistemas, quiero una configuración de despliegue reutilizable, para instalar el sistema en otros servidores compatibles.

**Flujo: Administrador → Acción del sistema → Base de datos.**

## HU15 | Consultar documentación del código

### DIAGRAMA DE INTERACCIÓN · SISTINVENTARIO

**ADMINISTRADOR**

- ACCIÓN
El administrador revisa la documentación y los módulos del sistema.

BASE DE
DATOS

1. RESPUESTA / REGISTRO EN BD
Se consulta la documentación disponible del proyecto y sus componentes.

2. HISTORIA DE USUARIO
Como desarrollador, quiero que el código esté documentado, para comprender los módulos y facilitar modificaciones.

**Flujo: Administrador → Acción del sistema → Base de datos.**

## HU16 | Mantener estándares de código

### DIAGRAMA DE INTERACCIÓN · SISTINVENTARIO

**ADMINISTRADOR**

- ACCIÓN
El administrador revisa la estructura y los estándares del proyecto.

BASE DE
DATOS

1. RESPUESTA / REGISTRO EN BD
Se conserva la documentación técnica y la estructura organizada del código.

2. HISTORIA DE USUARIO
Como desarrollador, quiero mantener una estructura y estilo uniformes, para facilitar el mantenimiento y la ampliación.



**Flujo: Administrador → Acción del sistema → Base de datos.**

# Conclusiones:

Síntesis del aporte de SistInventario para la administración de activos tecnológicos

- Control centralizado  
SistInventario reúne en un solo sistema los datos de los equipos, sus características, ubicación y responsables.

- Seguimiento y mantenimiento  
El registro de incidencias, reparaciones y bajas permite conservar el historial y conocer el estado de cada activo.

- Información confiable  
Las validaciones, los reportes y los respaldos ayudan a mantener la información organizada y disponible para consulta.

- Mejor toma de decisiones  
La información actualizada facilita planificar asignaciones, mantenimiento y renovación de los recursos tecnológicos.

**En conclusión, SistInventario busca mejorar la trazabilidad, el control y la gestión de los activos tecnológicos mediante la integración del Frontend, Backend y Base de Datos.**