# Verificar las muestras de Python del módulo 03

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa CPython **3.13.17** y MCP Python SDK **2.3.0**.

## Qué aprenderás

Usa esta referencia opcional de nivel intermedio junto con
[Pruebas y depuración](../../08-testing/README.md).
Forma parte de la estimación de 45–90 minutos de esa lección, sin incluir la configuración.
Ejecutarás las comprobaciones de las muestras de Python y distinguirás el tráfico MCP real de
las respuestas simuladas del proveedor.

## Requisitos previos

Completa [Primer servidor en Python](../../01-first-server/solution/python/README.md)
y lee el [Módulo 02](../../../02-Security/README.md) antes de los ejemplos de
autorización. Para repasar clientes, herramientas y transportes, consulta
[Conceptos básicos](../../../01-CoreConcepts/README.md). Empieza en la raíz del
repositorio con el entorno virtual de la lección sobre el primer servidor activo. Ejecuta
`python --version` para confirmar el intérprete.

## Cómo funcionan las comprobaciones

Un *fixture* prepara una prueba y limpia todo al terminar. Estos fixtures inician
servidores en la máquina local y generan claves de firma temporales. El proveedor
del modelo es simulado; las solicitudes a los servidores MCP son reales. No necesitas
una cuenta en la nube ni un token de acceso.

## Ejecutar la suite

### Paso 1: Instalar los paquetes de prueba

En el entorno activo, ejecuta:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Paso 2: Ejecutar ambos grupos de pruebas

Pasa ambos directorios a pytest para comprobar las muestras y la calculadora:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Una ejecución correcta termina con el recuento `passed` de pytest y sin errores. Si
pytest no puede importar un paquete, usa `python -m pip --version` para comprobar el
entorno antes de repetir el paso 1. Si falla una prueba, vuelve a ejecutar el paso 2 con
`-x` para detenerte ante el primer fallo y ver su nombre.

## Cobertura por raíz de muestra

Todas las rutas que aparecen a continuación son relativas a `03-GettingStarted`. Para conocer la terminología de tokens
(JWT y las claves públicas que se usan para verificarlo), consulta
[Autenticación sencilla](../../11-simple-auth/README.md).
MRTR significa [solicitud de varios intercambios][mrtr]: el
servidor puede pedirle más datos a su cliente.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Raíz de ejemplo | Cobertura |
| --- | --- |
| `01-first-server/solution/python` | Descubrimiento, ambas herramientas y una plantilla |
| `02-client/solution/python` | Cliente iniciado fuera de su propio directorio; búsqueda opcional de código mediante stdio |
| `03-llm-client/solution/python` | Resultado de la herramienta devuelto a un modelo simulado |
| `05-stdio-server/solution/python` | Cuatro herramientas y argumentos no válidos |
| `06-http-streaming/solution/python` | Progreso, enrutamiento y encabezados HTTP |
| `10-advanced/code/python` | Definiciones de herramientas, validación y cliente |
| `11-simple-auth/code/basic/python` | Verificación de tokens y `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Firma de tokens; sin servidor MCP |
| `11-simple-auth/solution/python` | Verificación de tokens y `Admin.Write` |
| `16-foundry-toolbox/python` | Encabezado Bearer, listado de herramientas y metadatos de aprobación frente a un sustituto local; sin Azure |
| `samples/python` | Herramientas de calculadora, división por cero y cliente |

Algunos ejemplos comparten funciones auxiliares: las dos muestras de autenticación usan las mismas
comprobaciones de tokens.
Ejecuta ambas rutas en el paso 2 para probar el código compartido además de
la calculadora. La suite también compila fragmentos de Python de lecciones seleccionadas
y ejecuta sin conexión el ejemplo de pruebas y la calculadora de Toolkit.

## Comprobaciones de protocolo y seguridad

El descubrimiento pregunta a un servidor qué admite. Los clientes fijan `mode="2026-07-28"`,
envían un `server/discover` real con
`client.session.send_discover("2026-07-28")`, validan `DiscoverResult` y
lo adoptan. En este SDK, solo `session.discover()` devuelve el resultado sintético
almacenado en caché que instala el modo fijado. La reserva automática al modo heredado y un
resultado sintético no demuestran compatibilidad moderna.
Otras pruebas inspeccionan los mensajes directamente. Comprueban el tipo de resultado,
si se pueden reutilizar los resultados, si las listas de herramientas repetidas mantienen el
mismo orden y si una versión no compatible devuelve `-32022`.
Las pruebas ejercitan las herramientas, los recursos y las plantillas de recursos. Estos
servidores no ofrecen prompts.

Las comprobaciones HTTP requieren solicitudes POST con metadatos coincidentes de versión, método y nombre, y sin
inicialización heredada, encabezados de sesión ni flujo GET independiente.
Las pruebas de autorización distinguen las credenciales ausentes o no válidas (401)
de las credenciales sin permiso para la operación (403). También
comprueban las firmas, el vencimiento y el emisor y destinatario previsto del token.
Las pruebas MRTR usan [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), un servidor de solicitud de datos
exclusivo para pruebas, en lugar de los ejemplos de muestreo eliminados. Ejercitan
llamadas reales por stdio y HTTP, aprobación/rechazo/cancelación, manipulación, vencimiento,
argumentos modificados, rechazo de continuaciones entre herramientas y entre llamadores, y
repeticiones idénticas. La prueba del sujeto autenticado sigue usando el verificador JWT
real de la solución de autenticación.

## Limitaciones

La suite no comprueba un proveedor de modelos real, el inicio de sesión ni la implementación.
El fixture de prueba guarda los registros en memoria; un reinicio pierde esos datos.
El estado sellado no impide que una repetición idéntica cree otro
registro. Las mutaciones en producción necesitan idempotencia duradera vinculada al llamador y
autorización por operación. El fixture no es una muestra de implementación.

Lecturas adicionales: [pruebas oficiales del SDK](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/)
y [autorización](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Comprueba lo que has entendido

Si una prueba del cliente del modelo pasa, ¿qué ruta comprobó? El modelo simulado
puede solicitar una herramienta y recibir su resultado a través de un cliente MCP y un
servidor reales. No probó tu cuenta de proveedor activa.

## Resumen y siguiente paso

Puedes usar las comprobaciones locales para ejercitar herramientas, transportes y autorización
sin enviar datos a un proveedor. Vuelve a
[Pruebas y depuración](../../08-testing/README.md) para diseñar tu propia comprobación.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->