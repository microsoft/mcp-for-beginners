# Cliente de Java para elicitar en modo URL

> Esta lección se basa en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este es un port a Java de `url_client.py`, el cliente de la lección
[laboratorio del modo URL](../../README.md#run-the-url-mode-lab). Solo usa la API moderna
API (`io.modelcontextprotocol.modern`) del SDK oficial de
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
y se comunica con el servidor Python `url_server.py`. No hay ningún servidor Java para este laboratorio.

El cliente muestra el nombre del servidor, la URL completa y el host de destino; después
pregunta antes de abrir nada. Nunca envía una solicitud a la propia URL y
solo conoce el resultado al reintentar la llamada original `tools/call`.

## Requisitos previos

- Temurin JDK 25 (comprobado con 25.0.5.1+2) y Maven 3.9.x.
- El entorno de [la solución en Python](../python/README.md) que ejecuta
  `url_server.py` y la comprobación de paridad.

## Compilar y probar

En `solution/java`:

```powershell
mvn -B -ntp verify
```

Espera `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` y
`BUILD SUCCESS`. La compilación genera `target/url-client.jar`.

## Ejecutar

A través de STDIO, el cliente inicia `../python/url_server.py` con `python` desde
tu `PATH`. Activa el entorno de Python y, después, en `solution/java`:

```powershell
java -jar target/url-client.jar
```

Añade `--python <path>` para usar otro intérprete, `--no-browser` para mostrar la
URL en lugar de abrir un navegador, o `--city` para cambiar la ciudad.

Escribe `open`. Se abre la página en tu navegador predeterminado. Inicia sesión como `local-process`,
introduce una clave inventada, como `demo-key-12345`, y selecciona **Conectar**. Vuelve a
la terminal y pulsa Intro.

Para HTTP, inicia el servidor en `solution/python` con su entorno activado:

```powershell
python -W error url_server.py --http
```

Luego, en otra terminal, en `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

El cliente envía `Bearer local-alice`, así que inicia sesión en la página como `local-alice`.
Esta ejecución usó `--no-browser`, y se pulsó Intro una vez antes de que terminara el
paso del navegador. El puerto y el ID del enlace cambian en cada ejecución:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

Reinicia el servidor, vuelve a ejecutar el cliente y escribe `decline` para ver un
resultado no satisfactorio claro:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Verificar la paridad con el cliente de Python

Con el entorno de Python activado, en `solution/java`, después de compilar:

```powershell
python -W error parity_check.py
```

Espera `Ran 6 tests` y `OK`. Cada escenario inicia un `url_server.py`,
nuevo porque el servidor recuerda una clave conectada. El script introduce las
respuestas de la persona y hace las veces de navegador: carga la página y luego
envía el formulario con el `Origin`propio de la página. No se abre ningún navegador real. Las pruebas demuestran:

- `test_http_open_connect_and_retry`: al enmascarar los puertos y los ID de enlace, las transcripciones de Java y
  Python son idénticas. Ambas muestran el consentimiento, un reintento anticipado,
  el paso del navegador y, después, `complete:`.
- `test_http_decline`: transcripciones idénticas que terminan con `error: decline:`.
- `test_http_unrecognized_answer_cancels`: transcripciones idénticas; una respuesta
  no reconocida cancela el proceso y nunca abre el navegador.
- `test_stdio_open_connect_and_retry`: transcripciones idénticas por STDIO, con
  el `local-process` inicio de sesión.
- `test_unknown_result_type_is_invalid_not_complete`: un proxy cambia la
  final `resultType` por `mystery`, y el cliente de Java falla en lugar de
  mostrar un resultado.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: un proxy elimina
  el `resultType`final, y el cliente de Java acepta el resultado como completo.
  Consulta [Qué hace y qué no hace aquí el SDK de Java](#what-the-java-sdk-does-and-doesnt-do-here).

Las pruebas de JUnit en `UrlClientTest` cubren la inspección de URL, el escape de caracteres de control
y de caracteres parecidos, el consentimiento y evitar abrir un enlace dos veces.

## Pasos del ejercicio y evidencias

Estos son los seis pasos del ejercicio de paridad en Java de la lección.

1. **Anunciar `elicitation.url` en cada solicitud.** El cliente registra únicamente
   un gestor de URL con `ToolSpec.urlElicitation`, y el SDK crea las capacidades del cliente
   para cada solicitud a partir de los gestores registrados. `url_server.py`
   rechaza una solicitud sin `elicitation.url` con `-32021` antes de crear
   un enlace, así que tanto la primera llamada como el reintento anticipado lo demuestran.
2. **Mostrar el servidor, la URL completa y el host; después, pedir consentimiento.** Consulta
   `UrlModeUser.consent`; las transcripciones coinciden con las del cliente de Python.
3. **Abrir solo después del `open`.** Solo `open` invoca `java.awt.Desktop.browse` (o
   muestra la URL con `--no-browser`). El cliente no tiene ninguna ruta de código que envíe
   una solicitud a la URL. `onlyOpenStartsTheBrowser` comprueba la regla de consentimiento.
4. **Reintentar la llamada original.** Cada `callOnce()` envía una nueva solicitud JSON-RPC
   con un ID nuevo. El reintento conserva los mismos argumentos, el `requestState`,
   exacto y `inputResponses.connect`. El servidor acepta el estado sellado, que
   vincula con quien llama y con los argumentos, y completa la operación.
5. **Rechazar un `resultType`.** desconocido. El SDK lo hace, como
   `test_unknown_result_type_is_invalid_not_complete` muestra. La ausencia de
   `resultType` es una carencia conocida que se describe a continuación.
6. **Mostrar las mismas líneas que el cliente de Python.** Las cuatro pruebas de transcripción
   comparan la salida completa, incluidas las líneas de `complete:` y `error: decline:` .

## Qué hace y qué no hace aquí el SDK de Java

- **¿Hace:** `ToolSpec.callOnce()` devuelve un `CallToolResult` o un
  `InputRequiredResult`, así que el cliente ejecuta las rondas por sí mismo y muestra cada
  `input_required` línea, igual que el cliente de Python. `call()` ejecutaría las rondas
  por ti mediante el gestor registrado; consulta
  [Ejecutar las rondas por cuenta propia](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **¿Hace:** Cada solicitud declara únicamente los modos de elicitation para los que tiene
  un gestor. Este cliente declara solo el modo URL. El cliente de Python declara
  los modos de formulario y URL a la vez, porque su SDK anuncia ambos para una misma devolución de llamada.
- **¿No hace:** Rechazar la ausencia de `resultType`. Desde 2026-07-28, un resultado
  incluye `resultType`, y un cliente considera que un valor ausente es `complete` solo
  para servidores de revisiones anteriores. Java SDK 2.2.0 decodifica un valor ausente como
  `complete` para todos los servidores, y los registros decodificados no indican si el valor
  estaba ausente, por lo que este cliente no puede añadir la comprobación. `url_client.py` lo rechaza.
- **Diferencia intencionada:** El fin de la entrada en la terminal cuenta como `cancel`.
  El cliente de Python se detiene con un `EOFError`.
- **Diferencia intencionada:** El cliente analiza las URL con `java.net.URI`, que
  es más estricto que el analizador de Python `urlsplit`. Cancela una URL que `URI` no se puede analizar.
  Lee el host de la autoridad sin procesar, por lo que los hosts no ASCII siguen mostrando el
  aviso de Punycode.
- **NO VERIFICADO:** Abrir un navegador real con `Desktop.browse`. Las pruebas automatizadas
  usan `--no-browser`, así que no se inicia ningún navegador.
- **No se incluye:** Un servidor Java en modo URL, el modo de formulario, Tasks y otras
  extensiones.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->