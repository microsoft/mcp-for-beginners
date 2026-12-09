# Escalar una aplicación MCP sin estado

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Los ejemplos ejecutables usan Python **3.13.17**, `mcp` **2.3.0**, y las
[dependencias fijadas](../../../../05-AdvancedTopics/requirements.txt) del módulo.

**Etapa 5 · Avanzado · 60–120 minutos estimados**, sin contar la configuración, las descargas
ni el aprovisionamiento en la nube. Completa el [Módulo 09](../../09-CaseStudy/README.md)
y prepara el [entorno de pruebas local](../README.md#run-and-validate).
El escalado aumenta la capacidad al añadir recursos o copias del servicio (réplicas).
Por ejemplo, la latencia p95 es el tiempo de respuesta en el que se completó el 95 %
de las solicitudes medidas o menos.
El tiempo de vida (TTL) es el intervalo durante el cual se puede reutilizar un resultado almacenado en caché.
Una operación idempotente se puede repetir sin provocar un efecto adicional.
Los eventos enviados por el servidor (SSE) transmiten eventos del servidor a través de HTTP. JSON-RPC es el
formato de mensaje utilizado para solicitudes y respuestas.

## Objetivos de aprendizaje

- Escalar réplicas sin depender del estado de la conexión MCP.
- Limitar la CPU, la E/S, la concurrencia y el costo del proveedor.
- Usar sugerencias de caché sin cruzar los límites de autorización.
- Diseñar el manejo de fallos y medir el rendimiento y la latencia de cola.

## Empezar con el protocolo real

Usa [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Expone una herramienta aritmética,
usa HTTP transmisible y
se vincula solo a la interfaz de bucle local, con comprobaciones de Host y Origin.

Desde `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

El servidor escucha en `http://127.0.0.1:8000` y sigue ejecutándose hasta que
presiones Ctrl+C. Un proceso en ejecución por sí solo no demuestra escalabilidad. Si el
puerto ya está en uso, detén el otro servicio local o elige un puerto libre en
una copia del ejemplo antes de volver a intentarlo.

Este es un **accesorio local** con datos públicos, no un despliegue autenticado.
Para cargas de trabajo protegidas, empieza con el
[ejemplo de OAuth](../mcp-oauth2-demo/README.md) y los
[requisitos de seguridad](../mcp-security/README.md) antes de exponer un servicio.

## Escalado horizontal y vertical

Cada solicitud actual incluye la versión del protocolo y las capacidades del cliente;
no hay negociación de inicialización ni `Mcp-Session-Id`. Las réplicas sin estado
pueden atender solicitudes independientes. El descubrimiento no crea sesiones persistentes,
y las listas del catálogo no varían según la conexión.

Mantén el estado de la aplicación en un servicio compartido autorizado, al que se acceda mediante
identificadores explícitos generados por el servidor. El
[accesorio de contexto](../../../../05-AdvancedTopics/samples/advanced_server.py) almacena deliberadamente sus
identificadores de corta duración en un solo proceso: demuestra la propiedad y la caducidad,
**no** un almacén distribuido. Colocarlo detrás de un balanceador de carga sin
reemplazar ese almacenamiento haría que los identificadores no estuvieran disponibles en otras réplicas.

Para el escalado vertical, reutiliza las conexiones con los proveedores, haz que la E/S admita cancelación,
evita bloquear el bucle de eventos y limita el trabajo por llamada. El servidor de búsqueda
reutiliza un cliente HTTP; `stream_observations` acepta solo entre 1 y 10 registros.
Usa un grupo de trabajadores con límites para las tareas que requieren mucha CPU, en lugar de crear una cantidad ilimitada de
tareas.

## Almacenamiento en caché

El descubrimiento, las listas y las lecturas de recursos incluyen `ttlMs` y `cacheScope`.
Respeta un TTL de cero y la distinción entre los datos públicos y privados de la caché.
Las claves de caché del contenido protegido deben incluir el contexto de autorización y
los parámetros pertinentes; una URI compartida por sí sola no basta.

Devuelve las herramientas en un orden estable e invalida los datos almacenados en caché de forma deliberada.
Nunca almacenes en caché un tiempo de espera agotado del servidor ascendente ni un fallo de autorización como si fueran un resultado
vacío y satisfactorio. Respeta la vigencia y las restricciones de licencia del proveedor.

## Fiabilidad y observabilidad

Establece plazos de extremo a extremo y tiempos de espera por proveedor. Limita los reintentos, añade variación aleatoria
cuando corresponda y exige idempotencia de la aplicación para los efectos secundarios que se reintenten.
Una respuesta desconectada no demuestra que una operación no se haya ejecutado.
Los ID de eventos SSE y la retransmisión de `Last-Event-ID` no forman parte del transporte actual;
vuelve a emitir una solicitud apropiada con un ID JSON-RPC nuevo.

Mide la tasa de solicitudes, la tasa de errores, la profundidad de la cola, el uso de recursos y la latencia p50/p95/p99.
Evita incluir tokens y datos privados de herramientas en la telemetría. Separa
los fallos de admisión, los fallos del proveedor y los errores del protocolo.

## Ejercicio y evidencias

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Estas son comprobaciones funcionales, no una prueba de capacidad. Diseña una prueba de carga
con una carga de trabajo fija, un límite de concurrencia, una latencia objetivo y un presupuesto de fallos.
Ejecútala contra dos réplicas protegidas y un almacén de contexto compartido. Las comprobaciones locales
no demuestran carga distribuida, escalado automático ni conmutación por error en la nube; eso
requiere un despliegue aprovisionado y mediciones.

## Comprobación y recapitulación

¿Pueden dos réplicas compartir de forma segura los identificadores de contexto de este accesorio tal como está escrito? No.
Los identificadores residen en un solo proceso. Un despliegue con varias réplicas necesita un
almacén compartido autorizado, comprobaciones en cada uso y mediciones de capacidad, en lugar de
suponer que las pruebas funcionales demuestran un objetivo de rendimiento.

## Qué sigue

**Anterior:** [llamar directamente a un modelo](../mcp-sampling/README.md) ·
**Siguiente:** [seguridad](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->