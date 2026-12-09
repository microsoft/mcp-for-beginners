# Adaptar un transporte sin cambiar MCP

Esta lección se basa en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17** y el `mcp` oficial del SDK **2.3.0**, fijado en
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avanzado · Duración estimada: 60–120 minutos**, sin incluir la configuración, las descargas
ni el aprovisionamiento en la nube. Completa el [Módulo 09](../../09-CaseStudy/README.md)
y prepara el [entorno de pruebas local](../README.md#run-and-validate).
Un transporte lleva mensajes MCP entre un cliente y un servidor.
Un mensaje problemático falla repetidamente al procesarse y requiere una política
de gestión deliberada, en lugar de un ciclo infinito de reintentos.
Una operación idempotente se puede repetir sin causar un efecto adicional.
Los eventos enviados por el servidor (SSE) son una forma de que un servidor envíe eventos mediante HTTP.
JSON-RPC es el formato de mensajes que se usa para las solicitudes y respuestas.
Una solicitud de varios viajes de ida y vuelta (MRTR) permite que un servidor solicite datos antes de que el cliente
reintente la operación con una respuesta.

## Objetivos de aprendizaje

- Separar la semántica de JSON-RPC/MCP del mecanismo de entrega de un transporte.
- Implementar colas acotadas, correlación de respuestas y limpieza de cancelaciones.
- Conservar los metadatos por solicitud y el comportamiento actual de detección.
- Evaluar diseños de Event Grid/Event Hubs sin inventar interfaces de SDK.
- Preferir transportes estándar cuando un cliente interoperable necesita conectarse.

## Ejecutar el ejemplo

El [transporte de cola](../../../../05-AdvancedTopics/samples/queue_transport.py) demuestra
el límite del adaptador. Usa devoluciones de llamada públicas de bajo nivel de `Server`,
flujos de memoria del SDK oficial y `ClientSession`.

Desde `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

El ejemplo de cola muestra una herramienta `echo` e imprime `Bounded queue transport`.
Las pruebas muestran el resumen de aprobadas y fallidas. Si no se puede importar `mcp`, activa
el entorno siguiendo la [configuración del módulo](../README.md#run-and-validate).

Dos colas acotadas de un mensaje transportan objetos `SessionMessage` entre el
cliente y el servidor. El SDK gestiona los ID de solicitud, la detección, los metadatos de versión,
los esquemas y las envolturas de respuesta. El adaptador inicia el servidor en un grupo
de tareas y lo cancela y espera a que finalice cuando se cierra la conexión. La validación de la carga
limita la entrada de eco a 1.000 caracteres.

Este es un **transporte didáctico en proceso**, no un formato de conexión de intermediario,
una cola duradera ni un mecanismo de autorización distribuido. No afirma tener
conectividad con Event Grid, Event Hubs, Kafka ni Pulsar. Un adaptador de red real
debe serializar y validar las tramas, y autenticar a sus pares de forma independiente.

## Conservar el contrato actual

Cada solicitud es autónoma; la detección no crea una sesión.
Usa `server/discover`, la versión y las capacidades del cliente por solicitud, y
`resultType` en los resultados. Las listas estables incluyen las sugerencias de caché actuales. Mantén la
identidad del mensaje del transporte separada del ID de solicitud de JSON-RPC.

Entrega las notificaciones de progreso y diagnóstico asociadas a una solicitud junto con la
operación que las origina. Devuelve resultados MRTR `input_required` y procesa el
reintento del cliente en lugar de hacer llamadas RPC inversas no solicitadas. Valida cualquier
estado de continuación y no infieras la autorización a partir de una partición de cola.

La entrega al menos una vez de un intermediario duradero no hace que una herramienta con efectos secundarios
se ejecute exactamente una vez. Define la idempotencia de la aplicación, la supresión de duplicados, una retención
acotada, plazos límite, cancelación y gestión de mensajes problemáticos. La reentrega
tras un resultado incierto no debe ejecutar silenciosamente dos veces una operación de pago.

## Alternativa HTTP estándar

El [ejemplo HTTP](../../../../05-AdvancedTopics/samples/http_server.py) usa el transporte HTTP Streamable
oficial y comprobaciones de Host/Origin para loopback. Ejecútalo desde el directorio del módulo:

```powershell
python samples\http_server.py
```

Las solicitudes POST actuales llevan `Mcp-Method` y `Mcp-Name` cuando es necesario.
`MCP-Protocol-Version` y los metadatos del cuerpo deben coincidir. Las transmisiones GET, los ID de evento
SSE, la retransmisión de `Last-Event-ID` y los encabezados de sesión del protocolo no forman parte del
transporte actual. Las notificaciones de cambios de larga duración usan un flujo POST
`subscriptions/listen` habilitado explícitamente.

El servidor aritmético local carece deliberadamente de autenticación y no contiene
datos protegidos. Usa el [ejemplo de OAuth](../mcp-oauth2-demo/README.md) antes de
diseñar una implementación remota protegida.

## Ejercicio de diseño de Event Grid y Event Hubs

Mantén un punto de conexión MCP estándar en el borde y usa el intermediario detrás de una herramienta,
a menos que tanto el cliente como el servidor implementen intencionadamente el mismo
transporte personalizado. Esto conserva la interoperabilidad del cliente y aísla la semántica
de entrega del intermediario del comportamiento del protocolo.

Para Event Grid, decide cómo un webhook confirma la recepción por separado de
la finalización de la herramienta, cómo se detectan los eventos duplicados y dónde se puede
recuperar una respuesta. Para Event Hubs, define las claves de partición, los puntos de control
de los consumidores, el orden y la retención. En ambos diseños, usa credenciales administradas, privilegios
mínimos, cifrado, telemetría segura y autorización por operación.

Prueba entregas fuera de orden, entregas duplicadas, mensajes demasiado grandes,
cancelaciones, solicitudes vencidas y respuestas perdidas. Mide la latencia y la profundidad de la cola
bajo una carga de trabajo acotada. Las pruebas del ejemplo de cola no demuestran la entrega activa de
intermediarios de Azure, su implementación ni su rendimiento; para ello se necesitan recursos aprovisionados
y pruebas independientes.

## Comprobación y resumen

¿El ejemplo de cola en proceso ofrece entrega duradera? No. Sus colas acotadas
demuestran el intercambio de mensajes y la limpieza en un solo proceso. Un adaptador distribuido
necesita un comportamiento de autenticación, entrega y repetición verificado de forma independiente,
sin dejar de preservar el contrato de solicitud y respuesta de MCP.

## Referencias

- [Requisitos del transporte](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [SDK de Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Qué sigue

**Anterior:** [ingeniería de contexto](../mcp-contextengineering/README.md) ·
**Siguiente:** [funcionalidades del protocolo](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->