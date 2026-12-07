# Pruebas y depuración

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0** y, opcionalmente, Inspector **2.17.0**.
El [directorio de pruebas](../../../../11-MCPServerHandsOnLabs/solution/tests) es código fuente ejecutable, no pseudocódigo.
Dedica entre 45 y 90 minutos, sin contar la configuración. Completa
[desarrollo de herramientas](../06-Tools/README.md) y la
[configuración sin conexión](../solution/README.md#run-without-external-services).
Las comprobaciones de la base de datos activa y del proveedor requieren los servicios opcionales de los laboratorios 04
y 07; aun así, puedes completar el recorrido sin conexión sin ellos.

## Objetivos de aprendizaje

- Implementar conjuntos de pruebas unitarias y de integración.
- Elegir límites adecuados para las pruebas de herramientas/base de datos.
- Depurar fallos de protocolo, aplicación, base de datos y proveedor.
- Validar el rendimiento con una carga realista.
- Supervisar los resultados con telemetría práctica.
- Automatizar comprobaciones deterministas en CI.

## Ejecutar el conjunto sin conexión

Desde `solution`, después de instalar `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Archivo de pruebas | Evidencia | No demuestra |
| --- | --- | --- |
| `test_protocol.py` | Enrutamiento real con el cliente/servidor oficial, todas las herramientas, orden determinista de la lista, MRTR, validación, almacenes denegados, errores de dependencias | Ejecución de políticas de la base de datos |
| `test_stdio.py` | Transporte de subproceso JSON-RPC real, descubrimiento, `resultType`, error de versión, error de recurso inexistente, MRTR, registro en stderr sin notificaciones de registro de protocolo | Autorización HTTP o interoperabilidad con el host |
| `test_database.py` | Configuración local a la transacción, vinculación de parámetros, contrato de reversión/liberación | Aplicación de RLS por PostgreSQL |
| `test_embeddings.py` | Cliente HTTP real con un transporte inyectado, contrato de implementación/cuerpo/audiencia, errores del proveedor | Una solicitud real a Foundry |
| `test_documents.py` | Instrucciones de destino actuales, sintaxis de Python/SQL, estructuras JSON, extractos de código fuente, enlaces locales | Comportamiento en tiempo de ejecución de la nube/configuración |
| `test_live_database.py` | RLS real con rol restringido y reutilización del grupo de conexiones cuando está configurado | Alta disponibilidad en la nube o escala de producción |

Los dobles de prueba implementan las interfaces externas del repositorio/proveedor. La aplicación
no contiene un modo simulado ni una opción para eludir controles. El arnés de conexión ejecuta una raíz de composición
exclusiva para pruebas con el mismo registro de herramientas y el SDK real.

## Inspeccionar el comportamiento de varias rondas

La prueba manual de MRTR inspecciona el resultado intermedio `InputRequiredResult`, confirma
la estructura del método/esquema y vuelve a intentarlo con `ElicitResult`. También prueba una
respuesta de almacén no autorizada y resultados de rechazo/cancelación. La prueba JSON-RPC
observa el mismo flujo en una tubería stdio real.

El cliente de prueba usa el modo actual y envía explícitamente `server/discover`,
valida y adopta la respuesta, y comprueba la versión de protocolo seleccionada.
Una prueba de regresión ejecuta el punto de entrada del cliente de ejemplo mediante el enrutamiento real del SDK
y exige una solicitud de descubrimiento, aunque el modo fijo use una caché de descubrimiento sintética.
No inicializa una sesión heredada ni infiere compatibilidad con el protocolo basándose únicamente
en la versión de un paquete.
`input_required` es un resultado intermedio, no un informe finalizado correctamente.

## Verificar PostgreSQL real por separado

Aprovisiona y carga datos iniciales en una base de datos dedicada, como se describe en
[el laboratorio 04](../04-Database/README.md). Configura `TEST_DATABASE_URL` con el inicio de sesión
restringido del entorno de ejecución y luego ejecuta:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

La prueba nunca crea ni elimina una base de datos. No acepta las credenciales de superusuario ni las de
`BYPASSRLS` como evidencia válida. Usa un grupo de conexiones de una sola conexión para
probar la reutilización del contexto, verifica los totales conocidos de Seattle/Redmond, comprueba la
denegación sin contexto, fuerza una reversión e intenta una escritura prohibida.

Sin ese DSN, pytest omite la comprobación activa. El resto del conjunto no demuestra
que PostgreSQL haya aplicado RLS. Usa una base de datos prescindible con datos de prueba, no
credenciales de producción.

## Depurar por límites

Empieza con `test_protocol.py` para el comportamiento de negocio y luego usa `test_stdio.py` para
la serialización/fragmentación. Ante fallos activos, comprueba la conectividad de la base de datos con el
inicio de sesión restringido antes de iniciar un host MCP. Verifica la configuración del proveedor
por separado con herramientas aprobadas y registros saneados.

Usa puntos de interrupción en `operation`, la transacción del repositorio y el adaptador del proveedor.
Registra el nombre de la herramienta, el resultado y la duración, no los valores de entrada ni los tokens de acceso.
Mantén stderr visible para el operador; nunca agregues llamadas de diagnóstico `print` a la
salida stdout del servidor stdio.

El servidor registra los mensajes mediante el módulo `logging` de Python en stderr. El registro
del protocolo MCP está obsoleto en 2026-07-28, por lo que el ejemplo no llama al asistente de
notificaciones de registro del SDK. La prueba de conexión comprueba que una solicitud que proporciona
la clave de metadatos `io.modelcontextprotocol/logLevel` sigue sin recibir
`notifications/message`, que la línea de registro del operador aparece en stderr y
que stdout contiene únicamente JSON-RPC. No llama al método persistente de nivel de
registro que se eliminó. Ejecuta el conjunto con las advertencias tratadas como errores para demostrar que la aplicación no usa
ningún asistente obsoleto del SDK:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Diseñar pruebas de carga significativas

La latencia es el tiempo que tarda una solicitud. La latencia p95 es el valor por debajo
del cual se sitúa el 95 % de las latencias de solicitud observadas. Un trabajo de integración continua (CI)
ejecuta comprobaciones automáticamente cuando hay cambios.

Usa datos sintéticos e identidades de carga separadas. Aumenta la concurrencia por etapas,
manteniendo fijo el corpus de consultas/relevancia. Mide la latencia p50/p95/p99, la tasa de
tiempos de espera agotados, la espera del grupo de conexiones, la CPU/E/S de la base de datos, la limitación del proveedor y la
corrección entre almacenes. Incluye cancelación, respuestas 429/5xx del proveedor, cachés frías y una consulta lenta
mientras otro almacén está activo.

Indica el tamaño del conjunto de datos, los límites del grupo de conexiones, la configuración de índices, el nivel de hardware/servicio,
la mezcla de solicitudes y la duración observada. Un ciclo rápido de herramientas simuladas es un microbenchmark de
enrutamiento, no un resultado de rendimiento ni de aislamiento de inquilinos en producción.

## Contrato de CI

CI debe usar CPython 3.13.17, instalar `solution/requirements-test.txt` y ejecutar
`python -m pytest -q` desde `solution`. El trabajo debe fallar con un código de salida distinto de cero.
Las comprobaciones predeterminadas no necesitan credenciales activas. Limita las credenciales de integración
a un trabajo protegido opcional; no las expongas a código no confiable.

Las compilaciones de contenedores, la implementación en la nube y la interacción con la interfaz de usuario son comprobaciones
independientes, no supuestos asociados a una prueba unitaria exitosa.

## Ejercicio

Introduce un almacén incorrecto en una solicitud exclusiva para pruebas y una respuesta mal formada del proveedor
en el transporte simulado. Confirma que cada caso falla en el límite esperado.
Luego elimina los cambios y vuelve a ejecutar las pruebas. Anota qué evidencia se necesitaría
para comprobar cada dependencia externa en un entorno real.

Comprueba lo que has aprendido: que pase `test_database.py` demuestra el contrato
de transacción simulado, no la aplicación real de RLS. Se necesita la prueba configurada con una base de datos
activa para comprobar la política en sí.

## Lo que aprendiste

Las pruebas demuestran propiedades únicamente en los límites que ejecutan.
[Anterior: búsqueda semántica](../07-Semantic-Search/README.md) |
[Siguiente: integración con VS Code](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->