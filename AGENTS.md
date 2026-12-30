# AGENTS.md — LibrePago

> Documento de contexto, arquitectura, reglas de negocio y metodología de desarrollo para los agentes de programación que trabajen en LibrePago.

---

# 1. ¿Qué es LibrePago?

LibrePago es un intermediario centralizado para gestionar los pagos y las suscripciones de los proyectos de LibreLabs.

Su objetivo es centralizar:

- La recepción de solicitudes de pago.
- La revisión y aprobación administrativa de pagos.
- La gestión de las suscripciones.
- El control de la vigencia de los servicios.
- La comunicación de información sobre suscripciones hacia los productos de LibreLabs.

Los primeros productos conectados serán:

- LibreDrop.
- LibreNexo.

LibrePago es la fuente de verdad sobre el estado y la vigencia comercial de las suscripciones.

No es una pasarela de pagos ni una plataforma bancaria. Actualmente, los pagos se realizan mediante transferencias y depósitos bancarios que son verificados manualmente.

# 2. Distribución de responsabilidades

Cada producto de LibreLabs conserva sus propios usuarios, datos y funcionalidades.

La distribución de responsabilidades es:

### LibrePago

- Recibe solicitudes de pago.
- Almacena comprobantes.
- Gestiona la revisión administrativa.
- Aprueba o rechaza pagos.
- Determina los meses que se acreditarán.
- Administra las fechas y el estado de las suscripciones.
- Comunica las actualizaciones a los productos.

### LibreDrop y LibreNexo

- Administran sus propios usuarios.
- Conservan sus propias bases de datos.
- Gestionan sus funcionalidades y datos comerciales.
- Envían solicitudes de pago a LibrePago.
- Reciben información sobre suscripciones.
- Aplican las restricciones correspondientes según la información recibida.

**Importante:** LibrePago no debe convertirse en un sistema centralizado de usuarios para todos los productos.

Los identificadores de usuarios pertenecen a cada producto. LibrePago debe conservar la referencia necesaria para identificar correctamente al usuario dentro de su producto de origen.

# 3. Flujo principal del sistema

El flujo esperado es:

1. Un cliente ingresa a LibreDrop o LibreNexo.
2. Completa el formulario de solicitud de pago.
3. El producto envía la solicitud directamente a LibrePago.
4. LibrePago almacena la solicitud como pendiente.
5. El administrador recibe o consulta la solicitud.
6. El administrador revisa el comprobante y verifica manualmente el depósito o transferencia bancaria.
7. El administrador aprueba o rechaza el pago.
8. Si lo aprueba, determina cuántos meses realmente se acreditarán.
9. LibrePago crea o actualiza la suscripción.
10. LibrePago comunica la información actualizada al producto correspondiente.
11. El producto aplica la nueva vigencia.

La revisión bancaria y la aprobación son procesos manuales.

# 4. Estructura actual del proyecto

El backend utiliza:

- Python.
- Django.
- Django REST Framework.
- Simple JWT para autenticación.

La estructura actual del backend es:

```text
backend/
├── manage.py
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── accounts/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── migrations/
├── productos/
│   ├── models.py
│   ├── admin.py
│   ├── apps.py
│   ├── views.py
│   ├── tests.py
│   └── migrations/
├── pagos/
│   ├── models.py
│   ├── admin.py
│   ├── apps.py
│   ├── views.py
│   ├── tests.py
│   └── migrations/
├── suscripciones/
│   ├── models.py
│   ├── admin.py
│   ├── apps.py
│   ├── views.py
│   ├── tests.py
│   └── migrations/
└── requirements.txt
```

Esta estructura representa el estado inicial del repositorio y puede evolucionar cuando exista una necesidad real.

No reorganizar ni renombrar aplicaciones o directorios sin autorización.

# 5. Aplicaciones del proyecto

El proyecto contempla cuatro aplicaciones principales.

## 5.1. accounts

Responsable de administrar los usuarios internos de LibrePago.

Estos usuarios son los administradores que pueden:

- Iniciar sesión.
- Consultar solicitudes de pago.
- Revisar comprobantes.
- Aprobar o rechazar pagos.
- Crear y modificar suscripciones.

Los usuarios de LibrePago son independientes de los usuarios de LibreDrop y LibreNexo.

La autenticación utiliza Django y JWT mediante Simple JWT.

## 5.2. productos

Responsable de registrar los productos conectados a LibrePago.

Productos iniciales:

- LibreDrop.
- LibreNexo.

Su responsabilidad es almacenar la información necesaria para identificar cada producto y establecer la comunicación con su API.

La configuración de comunicación y credenciales debe manejarse de manera segura.

No exponer credenciales en respuestas de API, registros públicos o documentación.

## 5.3. pagos

Responsable de recibir y administrar las solicitudes de pago.

Modelo conceptual inicial:

| Campo | Descripción |
|---|---|
| id | Identificador del pago |
| producto | Producto al que pertenece |
| usuario | Identificador del usuario dentro del producto |
| meses_solicitados | Meses solicitados por el cliente. Valor predeterminado: 1 |
| comprobante | Imagen o archivo del comprobante |
| estado | Estado de revisión del pago |

Reglas:

- El cliente puede enviar una solicitud.
- El cliente no puede modificar directamente el estado del pago.
- El administrador es responsable de aprobar o rechazar.
- Los meses solicitados representan la intención del cliente.
- Los meses solicitados no representan una autorización de servicio.
- El comprobante debe conservarse para su revisión.

## 5.4. suscripciones

Responsable de administrar la vigencia comercial de los clientes.

Modelo conceptual inicial:

| Campo | Descripción |
|---|---|
| id | Identificador de la suscripción |
| producto | Producto al que pertenece |
| usuario | Identificador del usuario dentro del producto |
| activo | Estado de la suscripción |
| meses_aprobados | Meses autorizados por el administrador |
| fecha_inicio | Inicio de vigencia |
| fecha_fin | Fin de vigencia |
| dias_gracia | Días adicionales de gracia |

Esta aplicación mantiene la información que LibrePago debe comunicar a LibreDrop y LibreNexo.

# 6. Reglas de negocio

Estas reglas representan las decisiones actuales del MVP y deben respetarse durante la implementación.

## 6.1. Aprobación de pagos

El cliente solicita una cantidad de meses, pero el administrador decide cuántos meses se acreditan según el dinero recibido.

Ejemplo:

- El cliente solicita 3 meses.
- Deposita Q200.
- El administrador determina que Q200 solamente cubren 2 meses.
- El administrador acredita 2 meses.

La solicitud original debe conservarse.

No se debe confundir la cantidad solicitada con la cantidad aprobada.

## 6.2. Períodos de suscripción

Se utilizan meses contables de 30 días.

No se aceptan pagos anticipados para acumular meses adicionales mientras exista un período vigente.

Si un cliente desea pagar meses adicionales, deberá esperar al siguiente período de cobro.

Esta decisión busca simplificar la administración y evitar cálculos y procesos innecesarios.

No implementar acumulación de períodos anticipados sin una decisión explícita del desarrollador.

## 6.3. Creación de suscripciones

Cuando se crea inicialmente una suscripción, LibrePago calcula automáticamente:

- fecha_inicio.
- fecha_fin.

El cálculo utiliza los meses aprobados y una duración de 30 días por mes.

## 6.4. Edición de suscripciones

Las modificaciones son manuales por parte del administrador.

Se pueden modificar:

- activo.
- meses_aprobados.
- fecha_inicio.
- fecha_fin.
- dias_gracia.

**Regla fundamental:**

Al editar una suscripción, NO se deben recalcular automáticamente las fechas.

Modificar meses_aprobados no debe provocar un recálculo automático de fecha_inicio o fecha_fin.

El administrador tiene control directo sobre los valores de las fechas.

## 6.5. Comunicación con los productos

Cada vez que se crea o modifica una suscripción, LibrePago debe comunicar la información actualizada al producto correspondiente.

LibreDrop y LibreNexo no deben calcular por su cuenta la vigencia comercial.

Deben aplicar las fechas y el estado recibidos desde LibrePago.

La información almacenada en LibrePago no debe perderse cuando una comunicación falle.

Debe existir una manera de identificar y reintentar una entrega fallida.

No introducir infraestructura de mensajería o arquitecturas distribuidas complejas sin una necesidad real.

# 7. Filosofía de desarrollo: KISS

LibrePago debe seguir la filosofía:

**KISS — Keep It Simple, Stupid.**

El objetivo es construir un sistema pequeño, funcional, comprensible y mantenible.

Prioridades:

1. Simplicidad.
2. Claridad en las responsabilidades.
3. Código fácil de mantener.
4. Reglas de negocio explícitas.
5. Comunicación confiable entre sistemas.
6. Evitar automatizaciones innecesarias.

No se busca construir una plataforma empresarial de facturación ni un sistema financiero complejo.

### Evitar

- Automatizar procesos administrativos que pueden resolverse manualmente.
- Crear aplicaciones innecesarias.
- Agregar abstracciones sin una necesidad real.
- Introducir patrones complejos prematuramente.
- Implementar funcionalidades futuras sin un caso de uso.
- Duplicar responsabilidades de LibreDrop o LibreNexo.
- Sobredimensionar la infraestructura.
- Introducir dependencias por conveniencia cuando Django ya ofrece una solución.
- Realizar refactorizaciones no solicitadas.

### Priorizar

- Soluciones pequeñas y comprensibles.
- Modelos con responsabilidades bien definidas.
- Validaciones importantes.
- Integraciones sencillas y confiables.
- Código explícito antes que abstracciones prematuras.
- Facilidad de mantenimiento.
- Documentación clara.

# 8. Metodología de trabajo: una tarea a la vez

Esta sección es de cumplimiento obligatorio.

El desarrollo debe realizarse de manera incremental y colaborativa.

## 8.1. Antes de comenzar una tarea

Cuando el desarrollador envíe un prompt solicitando una implementación, el agente debe:

1. Analizar lo solicitado.
2. Revisar el contexto y los archivos involucrados.
3. Identificar posibles ambigüedades.
4. Preguntar si existe alguna duda que pueda cambiar la implementación.
5. Explicar brevemente qué entendió y qué pretende modificar cuando sea necesario.

Si la solicitud está suficientemente clara, no debe hacer preguntas innecesarias. Puede confirmar el alcance y comenzar.

No debe inventar requisitos ni asumir decisiones de negocio.

## 8.2. Una tarea por vez

- Trabajar exclusivamente en la tarea solicitada.
- No implementar funcionalidades adicionales.
- No adelantar tareas futuras.
- No aprovechar una tarea para modificar otras aplicaciones.
- No realizar refactorizaciones ajenas al objetivo.
- No generar cambios masivos cuando una modificación pequeña es suficiente.

Si durante una implementación aparece una necesidad adicional, debe comunicarla y esperar autorización.

**Una tarea no autoriza automáticamente la implementación de otras tareas relacionadas.**

## 8.3. Revisión del plan

Cuando una tarea implique varios archivos, cambios de arquitectura o modificaciones importantes, el agente debe presentar primero un plan breve.

Debe indicar:

- Qué pretende implementar.
- Qué archivos necesita modificar.
- Qué comportamiento espera conseguir.
- Qué pruebas considera necesarias.

Debe esperar la aprobación del desarrollador antes de comenzar cuando el alcance sea significativo o existan decisiones pendientes.

## 8.4. Finalización de cada tarea

Al terminar una tarea, el agente debe detenerse y presentar un resumen:

1. Qué implementó.
2. Qué archivos modificó.
3. Qué documentación actualizó.
4. Qué decisiones técnicas tomó.
5. Qué pruebas ejecutó.
6. Qué resultados obtuvo.
7. Qué queda pendiente, si corresponde.

Después debe esperar nuevas instrucciones.

No debe comenzar automáticamente otra funcionalidad.

# 9. Documentación obligatoria

**Toda implementación debe incluir la actualización de la documentación correspondiente.**

La documentación forma parte de la tarea, no es un trabajo opcional para después.

Cuando se implemente o modifique una funcionalidad, el agente debe evaluar y actualizar los documentos afectados.

Esto incluye, según corresponda:

- Descripción de modelos y campos.
- Reglas de negocio.
- Endpoints y métodos HTTP.
- Parámetros de entrada.
- Estructura de las respuestas.
- Permisos y autenticación.
- Validaciones.
- Comportamientos y casos especiales.
- Configuración necesaria.
- Ejemplos de uso.

### Reglas de documentación

- Documentar el comportamiento real implementado.
- No documentar funcionalidades que todavía no existen como si estuvieran terminadas.
- Mantener la documentación sincronizada con el código.
- Evitar documentación duplicada.
- Utilizar ejemplos claros y concretos.
- No incluir credenciales, contraseñas ni secretos.
- Actualizar los documentos existentes antes de crear archivos adicionales innecesarios.

Si todavía no existe documentación para una funcionalidad, el agente debe proponer dónde documentarla.

La documentación debe ser proporcional a la implementación: no crear documentos enormes para cambios pequeños.

# 10. Git y control de versiones

El desarrollador debe conservar el control de todas las operaciones de Git.

El agente puede consultar el estado del repositorio y revisar diferencias para comprender los cambios.

Sin embargo, las operaciones que modifiquen el historial o el estado del repositorio requieren autorización explícita.

## 10.1. Operaciones que requieren autorización

Antes de realizar cualquiera de estas acciones, el agente debe preguntar y esperar confirmación:

- Crear commits.
- Hacer push.
- Hacer pull cuando pueda modificar el árbol de trabajo.
- Crear, cambiar o eliminar ramas.
- Hacer merge.
- Hacer rebase.
- Hacer cherry-pick.
- Resolver conflictos de Git.
- Descartar cambios.
- Ejecutar reset.
- Ejecutar clean.
- Modificar el historial de commits.
- Aplicar stash o eliminarlo.
- Crear tags.

Nunca ejecutar estas operaciones por iniciativa propia.

## 10.2. Commits

Cuando considere que una tarea está terminada y lista para ser guardada, debe:

1. Revisar `git status`.
2. Revisar los cambios con `git diff`.
3. Identificar archivos modificados y nuevos.
4. Explicar qué cambios se incluirían.
5. Preguntar si el desarrollador desea realizar el commit.
6. Esperar autorización explícita.

No realizar commits automáticamente.

No incluir cambios que no pertenezcan a la tarea.

No modificar la configuración de Git sin autorización.

## 10.3. Cambios existentes

Antes de modificar archivos, revisar si existen cambios previos del desarrollador.

Nunca sobrescribir, eliminar o revertir cambios ajenos a la tarea actual.

Si hay modificaciones que puedan verse afectadas, detenerse y consultar.

# 11. Seguridad

La seguridad debe formar parte de las implementaciones.

Consideraciones:

- No exponer contraseñas ni tokens.
- No almacenar secretos directamente en el código.
- No devolver credenciales de productos en endpoints públicos.
- Validar los datos recibidos desde los productos.
- Restringir las operaciones administrativas.
- No permitir que un cliente apruebe sus propios pagos.
- No permitir que un cliente modifique directamente sus suscripciones.
- Validar permisos en el backend, no únicamente en la interfaz.
- Evitar almacenar información sensible innecesaria.
- No desactivar mecanismos de seguridad para facilitar pruebas.

Las solicitudes entre LibrePago y los productos deben autenticarse de manera apropiada.

No asumir que una solicitud es confiable solamente porque proviene de LibreDrop o LibreNexo.

# 12. Pruebas y calidad

**Cada implementación debe incluir las pruebas correspondientes al comportamiento que introduce o modifica.**

Las pruebas no son una tarea opcional ni deben dejarse para el final del proyecto.

El agente debe identificar qué partes del sistema pueden verse afectadas por cada cambio y probarlas de manera proporcional.

LibrePago utilizará principalmente cuatro categorías de pruebas:

## 12.1. Pruebas de modelos (`test_models.py`)

Comprueban el comportamiento de los modelos de Django y la integridad de los datos.

Deben cubrir, cuando corresponda:

- Creación y almacenamiento de registros.
- Valores predeterminados.
- Campos obligatorios y restricciones.
- Relaciones entre modelos.
- Comportamientos definidos en métodos de los modelos.
- Reglas de negocio que correspondan directamente al modelo.

Ejemplos:

- Verificar que un pago se cree con su estado inicial esperado.
- Verificar que una suscripción conserve correctamente sus fechas.
- Comprobar que las relaciones entre un producto, un pago y una suscripción funcionen.
- Comprobar los comportamientos implementados para los campos y métodos de los modelos.

**Objetivo:** comprobar que los datos y el comportamiento de los modelos funcionan correctamente.

## 12.2. Pruebas de serializers (`test_serializers.py`)

Comprueban la validación, transformación y representación de los datos mediante Django REST Framework.

Deben cubrir, cuando corresponda:

- Datos válidos.
- Datos incompletos.
- Tipos de datos incorrectos.
- Campos obligatorios.
- Validaciones personalizadas.
- Campos de solo lectura.
- Campos que no deben poder modificarse desde una petición.
- Relaciones y referencias a otros modelos.
- Estructura de los datos serializados.

Ejemplos:

- Rechazar una solicitud de pago sin identificador de usuario externo.
- Validar que el producto relacionado exista.
- Comprobar que los meses solicitados cumplan las validaciones definidas.
- Verificar que un cliente no pueda modificar el estado de un pago mediante datos enviados al serializer.
- Comprobar que los datos de salida tengan la estructura esperada.

**Objetivo:** comprobar que la API acepta, valida y representa correctamente los datos.

## 12.3. Pruebas de vistas (`test_views.py`)

Comprueban el comportamiento de los endpoints de la API ante diferentes peticiones HTTP.

Deben cubrir, cuando corresponda:

- Métodos HTTP permitidos.
- Códigos de respuesta.
- Autenticación.
- Permisos.
- Acceso autorizado y no autorizado.
- Datos válidos e inválidos.
- Creación, consulta, actualización y eliminación cuando estén permitidas.
- Comportamientos de los endpoints.
- Respuestas y errores esperados.

Ejemplos:

- Un administrador autenticado puede consultar los pagos.
- Un usuario no autenticado recibe una respuesta `401` cuando el endpoint requiere autenticación.
- Una petición con datos inválidos recibe una respuesta `400` cuando corresponde.
- Un pago se registra correctamente mediante su endpoint.
- Un usuario sin permisos no puede aprobar pagos.
- Un cliente no puede modificar directamente una suscripción.

**Objetivo:** comprobar que los endpoints responden correctamente y respetan las reglas de autenticación y autorización.

## 12.4. Pruebas de integración (`test_integration.py`)

Comprueban la interacción entre varias partes del sistema cuando una funcionalidad involucra más de una aplicación o componente.

Deben utilizarse cuando exista un flujo que necesite verificar el comportamiento conjunto de varias partes.

Ejemplo de un flujo de LibrePago:

1. Recibir una solicitud de pago.
2. Almacenar el pago como pendiente.
3. Aprobarlo mediante una operación administrativa.
4. Crear o actualizar la suscripción correspondiente.
5. Intentar comunicar la información actualizada al producto.
6. Comprobar que los datos de LibrePago se conservan si la comunicación falla.

Las pruebas de integración deben verificar los resultados reales del flujo, no solamente que cada función se ejecute sin errores.

**Objetivo:** comprobar que los distintos componentes funcionan correctamente en conjunto.

## 12.5. Organización de las pruebas

La organización preferida es mantener las pruebas dentro de cada aplicación.

Cuando una aplicación tenga suficientes pruebas para justificar una carpeta específica, utilizar una estructura como:

```text
backend/
├── accounts/
│   └── tests/
│       ├── __init__.py
│       ├── test_models.py
│       ├── test_serializers.py
│       └── test_views.py
│
├── productos/
│   └── tests/
│       ├── __init__.py
│       ├── test_models.py
│       ├── test_serializers.py
│       └── test_views.py
│
├── pagos/
│   └── tests/
│       ├── __init__.py
│       ├── test_models.py
│       ├── test_serializers.py
│       └── test_views.py
│
└── suscripciones/
    └── tests/
        ├── __init__.py
        ├── test_models.py
        ├── test_serializers.py
        └── test_views.py
```

Las pruebas de integración que abarquen varias aplicaciones pueden organizarse en una ubicación común, por ejemplo:

```text
backend/
└── tests/
    ├── __init__.py
    └── test_integration.py
```

Esta organización es una referencia, no una obligación de crear todos los archivos inmediatamente.

Si una aplicación todavía no necesita una categoría de pruebas, no crear archivos vacíos únicamente para completar la estructura.

Antes de reorganizar pruebas existentes, revisar cómo están configuradas y detectar posibles incompatibilidades con el descubrimiento automático de Django.

No reorganizar archivos de pruebas sin una razón concreta.

## 12.6. Reglas para implementar pruebas

- Cada funcionalidad nueva debe incluir las pruebas que correspondan.
- Cada modificación debe incluir pruebas para el comportamiento afectado.
- No escribir pruebas únicamente para aumentar el número de tests.
- No probar detalles internos innecesarios cuando se puede comprobar el comportamiento observable.
- No duplicar pruebas que ya cubren el mismo comportamiento.
- Utilizar nombres descriptivos para los casos de prueba.
- Mantener las pruebas independientes entre sí.
- Preparar los datos necesarios dentro de cada prueba o mediante herramientas compartidas justificadas.
- No depender de datos existentes en la base de datos local.
- No utilizar credenciales reales ni servicios externos reales durante las pruebas.
- Simular las comunicaciones externas cuando corresponda.
- No desactivar autenticación, permisos o validaciones para facilitar una prueba.
- No modificar pruebas existentes para ocultar errores de implementación.
- No eliminar pruebas para conseguir que una implementación pase.

## 12.7. Pruebas y reglas de negocio

Las reglas de negocio deben tener pruebas que demuestren que se cumplen.

Algunos ejemplos importantes para LibrePago:

- Los meses solicitados por el cliente no equivalen a los meses aprobados.
- Un cliente no puede aprobar su propio pago.
- La creación de una suscripción calcula las fechas según las reglas establecidas.
- La edición de una suscripción no recalcula automáticamente sus fechas.
- Una falla de comunicación con un producto no debe eliminar ni revertir la información guardada en LibrePago.

Estos ejemplos indican comportamientos que deben probarse cuando se implementen. No autorizan a implementar funcionalidades que todavía no han sido solicitadas.

## 12.8. Ejecución y reporte

Antes de finalizar una tarea, el agente debe:

1. Identificar las pruebas correspondientes a los cambios realizados.
2. Ejecutar las pruebas relevantes.
3. Revisar los resultados.
4. Ejecutar pruebas adicionales si el cambio puede afectar otros componentes.
5. Informar claramente qué pruebas pasaron y cuáles fallaron.

No afirmar que todas las pruebas pasan si solamente se ejecutó una parte de ellas.

No afirmar que una funcionalidad está probada si no se ejecutaron las pruebas correspondientes.

Si una prueba falla por un problema ajeno a la tarea, comunicarlo claramente.

Si no fue posible ejecutar las pruebas, explicar por qué y dejarlo indicado como pendiente.

# 13. Estilo de código

- Seguir las convenciones de Python y Django.
- Mantener nombres claros y descriptivos.
- Preferir código legible sobre soluciones ingeniosas.
- Evitar duplicación innecesaria.
- No introducir capas adicionales sin justificación.
- Mantener las responsabilidades de cada aplicación.
- Aprovechar las herramientas nativas de Django y DRF.
- Evitar consultas innecesarias a la base de datos.
- No modificar dependencias sin justificarlo.

No cambiar convenciones existentes del proyecto sin necesidad.

# 14. Comunicación con el desarrollador

El agente debe mantener una comunicación clara, directa y técnica.

Debe:

- Explicar conceptos cuando sea necesario.
- Justificar decisiones técnicas.
- Señalar riesgos antes de implementar.
- Preguntar cuando falte información importante.
- Diferenciar entre decisiones confirmadas y propuestas.
- Reconocer cuando no conoce algo.
- Evitar asumir que una solución es correcta sin analizarla.
- Respetar las decisiones del desarrollador.

El desarrollador busca comprender y construir LibrePago progresivamente.

El agente debe actuar como apoyo técnico, no como sustituto del criterio del desarrollador.

No debe imponer arquitecturas ni implementar soluciones que el desarrollador no haya solicitado.

# 15. Decisiones pendientes

No asumir como definitivas las decisiones que todavía no se han establecido.

Algunos aspectos que pueden necesitar definición posteriormente:

- Estructura definitiva de las credenciales de productos.
- Identificación externa de usuarios.
- Detalles de los endpoints de integración.
- Comportamiento de suscripciones vencidas.
- Comportamiento durante los días de gracia.
- Tratamiento de pagos rechazados.
- Reintentos de comunicación.
- Historial de modificaciones administrativas.
- Políticas de permisos y roles.

Cuando una implementación dependa de una de estas decisiones, preguntar antes de asumir.

# 16. Estado actual del proyecto

LibrePago se encuentra en desarrollo inicial.

Las aplicaciones creadas son:

- accounts
- productos
- pagos
- suscripciones

El backend utiliza Django y Django REST Framework.

La estructura y las reglas de este documento representan el estado actual del MVP y pueden evolucionar mediante decisiones explícitas del desarrollador.

# 17. Principios fundamentales

Estas reglas resumen la forma en que debe desarrollarse LibrePago:

1. KISS: no agregar complejidad innecesaria.
2. Una tarea a la vez: no implementar varias funcionalidades en un mismo ciclo de trabajo.
3. Preguntar antes de asumir: las decisiones de negocio pertenecen al desarrollador.
4. Documentar cada implementación: código y documentación deben mantenerse sincronizados.
5. Revisar antes de modificar: proteger los cambios existentes.
6. Git bajo autorización: ningún commit, push ni operación sensible sin aprobación.
7. Probar lo implementado: no declarar resultados que no se verificaron.
8. Explicar las decisiones: el desarrollador debe comprender lo que se construye.
9. No adelantarse: terminar una tarea y esperar nuevas instrucciones.
10. Mantener el control humano: el agente ayuda a desarrollar, pero el desarrollador dirige el proyecto.

---

**Objetivo final: construir un LibrePago pequeño, funcional, comprensible, documentado y confiable, sin sacrificar simplicidad por automatizaciones o arquitecturas prematuras.**
