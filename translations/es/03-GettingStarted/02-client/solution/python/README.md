# Cliente MCP de Python

Esta lección está dirigida a [la especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ejecuta un cliente que inicia y se comunica con un servidor MCP local.

## Qué aprenderás

Descubre las capacidades del servidor, lee un recurso y llama a una herramienta.

## Requisitos previos

Usa CPython **3.13.17** y **mcp==2.3.0**.

## Configurar y ejecutar

Desde este directorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

En macOS o Linux, actívalo con `source .venv/bin/activate`.
El cliente inicia `server.py` mediante stdio con `sys.executable`, descubre
el servidor, enumera las herramientas y los recursos, lee `greeting://World` y llama a
`add(1, 7)`. El resultado de la herramienta es `{"result": 8}`.
Stdio significa que los procesos intercambian mensajes mediante la entrada y la salida estándar;
`sys.executable` identifica el intérprete de Python que ejecuta el cliente.

## Lo que aprenderás

`Client(..., mode="2026-07-28")` impide la alternativa automática a un protocolo de enlace heredado
(un intercambio inicial de negociación del protocolo). El modo fijado almacena en caché un
resultado de descubrimiento sintético: un valor generado
localmente en lugar de recibirlo del servidor. Como resultado,
`session.discover()` puede devolver un resultado sin contactar con el servidor. El cliente
usa explícitamente `send_discover("2026-07-28")`, valida `DiscoverResult` y
adopta el resultado devuelto para las solicitudes posteriores.
Los objetos de resultado tipados exponen `.tools`, `.resources` y `.resource_templates`;
no son listas sin más.

Desde la raíz del repositorio, ejecuta las
[pruebas compartidas de Python](../../../tests/python/README.md).
También ejecutan el cliente desde un directorio de trabajo diferente.

Para un ejercicio opcional de búsqueda local de código, consulta
[búsqueda de código a través de stdio](./code-lookup/README.md). Explora la diferencia
entre seleccionar una carpeta, los permisos del proceso y la exposición de datos del modelo.

Patrón de origen: [transportes de cliente del SDK oficial](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Solución de problemas

Si el cliente no puede importar `mcp`, activa el entorno en el que instalaste
los requisitos. Si falla la detección, comprueba el mensaje de error y verifica que los
archivos del cliente y del servidor estén presentes en este directorio de la solución.

## Comprueba tu comprensión

¿Por qué este cliente envía una solicitud explícita de descubrimiento? El modo fijado por sí solo puede
devolver un resultado sintético almacenado en caché en lugar de contactar con el servidor.

## Resumen

El cliente inicia un servidor, descubre sus capacidades y llama a una herramienta.

## Qué sigue

Continúa con la [lección del cliente LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->