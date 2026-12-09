# Contexto explícito y manejadores emitidos por el servidor

Esta lección se basa en la [especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
El ejemplo usa Python **3.13.17** y el SDK oficial `mcp` **2.3.0**.

**Etapa 5 · Avanzado · Estimado: 60–120 minutos**, sin incluir la configuración, las descargas
y el aprovisionamiento en la nube. Completa el [Módulo 09](../../09-CaseStudy/README.md)
y prepara el [entorno de pruebas local](../README.md#run-and-validate).
Un identificador es un identificador opaco que se utiliza para hacer referencia al estado almacenado en el servidor. OS significa
sistema operativo.

## Objetivos de aprendizaje

- Pasa el contexto explícitamente mediante los argumentos de las herramientas y los URI de los recursos.
- Distingue la selección de contexto del permiso para acceder a los datos.
- Crea, usa, deja caducar y revoca un identificador de contexto opaco.
- Diseña un estado entre llamadas sin sesiones de protocolo.

## Por qué esto reemplaza a Roots

Una aplicación suele necesitar que varias llamadas hagan referencia al mismo documento. Eso
no requiere que un cliente anuncie raíces del sistema de archivos ni que un servidor recuerde
una conexión inicializada. Elige uno de estos tres patrones actuales:

| Requisito | Patrón |
| --- | --- |
| Contexto pequeño | Pasar un nombre de documento permitido como argumento |
| Contenido direccionable | Leer `lesson://documents/weather` |
| Estado entre llamadas | Pasar un identificador opaco generado por el servidor como argumento |

Ni un URI ni un identificador constituyen una decisión de autorización. Una ruta del sistema de archivos proporcionada
no concede permiso para leer esa ruta.

## Ejecutar el ejemplo

Desde `05-AdvancedTopics`, instala los [requisitos fijados](../../../../05-AdvancedTopics/requirements.txt)
en un entorno virtual y luego ejecuta:

```powershell
python samples\advanced_client.py
```

El [servidor](../../../../05-AdvancedTopics/samples/advanced_server.py) utiliza una pequeña lista de documentos públicos permitidos
en lugar de aceptar rutas arbitrarias del sistema de archivos. El
[cliente](../../../../05-AdvancedTopics/samples/advanced_client.py) abre `weather`, pasa el identificador devuelto
a `read_context` y lo cierra en un bloque `finally`. Utiliza
`Client(..., mode="2026-07-28")`; no hay ningún protocolo de inicialización.

El `ContextStore` asocia cada identificador con el principal del sistema operativo local, lo expira
después de 60 segundos y vuelve a comprobar la lista de documentos permitidos en cada lectura. La revocación
elimina el identificador. Los identificadores desconocidos, expirados, de otro propietario y revocados producen
el mismo error para que quienes llaman no puedan distinguir el identificador de otro usuario.

Este es un **ejemplo de contexto solo de stdio**. Su asociación con el usuario del SO es adecuada
para un subproceso iniciado localmente, no para un servidor HTTP remoto compartido. Una versión desplegada
debe obtener la identidad principal del middleware de autenticación validado,
no de un argumento de herramienta, metadatos del cliente ni un encabezado de solicitud arbitrario.
Almacene los identificadores en un backend compartido autorizado si varias réplicas los necesitan.
Mantenga las comprobaciones de caducidad y autorización por operación incluso cuando el identificador sea
criptográficamente impredecible.

## Demostrar que se deniega al llamante B el identificador de A

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` en
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) ejecuta dos clientes en proceso contra un único
`ContextStore` compartido, con los principales `alice` y `bob`,
y negocia `2026-07-28`. Alice abre un contexto y obtiene un identificador. Bob
reutiliza ese identificador exacto y recibe el mismo error `Context unavailable` que
un identificador falsificado, así que el error no revela que el identificador exista. La
operación `close_context` de Bob también falla, y Alice aún puede leer después. Elimina la
comprobación `entry.principal != principal` en `ContextStore.read` y esta prueba
falla. Un identificador hace referencia a un estado; nunca autoriza a quien lo usa.

## MRTR no es una sesión

Cuando una herramienta necesite más información no sensible, devuelve un `InputRequiredResult`
y permite que el cliente vuelva a intentar la operación original con `inputResponses`.
La [lección sobre el protocolo](../mcp-protocol-features/README.md) pone en práctica ese flujo.
Si usas `requestState`, vincula el estado protegido contra alteraciones con el principal,
la operación, los parámetros y un vencimiento breve; aplica el uso único en el servidor cuando
la operación lo requiera. Este ejemplo no necesita `requestState` porque la elección de audiencia
solo afecta a un informe breve de solo lectura.

## Ejercicio

Ejecuta las pruebas de contexto y luego añade un tercer documento a la lista de permitidos del servidor.
Verifica que un nombre desconocido, una cadena de recorrido, un propietario incorrecto, un identificador caducado
y un identificador cerrado fallen. Explica dónde proporcionaría la autenticación la identidad en
una implementación remota.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Historia: cómo solía funcionar Roots

> [!NOTE]
> Antes de `2026-07-28`, un servidor podía enviar una solicitud `roots/list` no solicitada
> para averiguar qué directorios exponía el cliente. Roots está obsoleto en
> `2026-07-28` y podrá eliminarse a partir del 2027-07-28; esa
> fecha no garantiza su eliminación. Un servidor que aún necesite raíces por
> compatibilidad las solicita dentro de un resultado `input_required` de MRTR, no como una
> solicitud iniciada por el servidor. Las raíces nunca fueron un límite de control de acceso:
> el cliente no las aplica, así que el servidor sigue autorizando cada ruta.
> En su lugar, enseña a usar argumentos explícitos, URI de recursos y referencias generadas por el servidor,
> como hace esta lección.

## Comprobar y recapitular

¿La posesión de un identificador demuestra que quien llama puede leer un documento? No. El
servidor debe verificar quién llama y el vencimiento en cada lectura. Este ejemplo local vincula
los identificadores al usuario del sistema operativo; un servicio compartido necesita una entidad
autenticada y almacenamiento compartido adecuado.

## Referencias

- [Funciones obsoletas y reemplazos](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Ciclo de vida sin estado](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Solicitudes de múltiples viajes de ida y vuelta](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Qué sigue

**Anterior:** [contenido multimodal](../mcp-multi-modality/README.md) ·
**Siguiente:** [enrutamiento](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->