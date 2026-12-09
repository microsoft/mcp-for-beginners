# Paginación y conjuntos de resultados grandes

Esta lección está dirigida a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermedio. **Tiempo estimado:** 45–90 minutos, sin incluir la configuración
y las descargas. Usa CPython `3.13.17` y el SDK oficial `mcp` `2.3.0`.

Antes de empezar, completa [implementación práctica](../README.md) o
asegúrate de saber ejecutar un cliente y un servidor de Python mediante la entrada/salida estándar
(`stdio`). Un cursor es un marcador proporcionado por el servidor para la página siguiente; un
cursor opaco es aquel que el cliente trata como un valor sin interpretar.

Aprende a devolver páginas acotadas, conservar un cursor opaco, mantener un orden estable
y rechazar cursores no válidos. El
[servidor](../../../../04-PracticalImplementation/pagination/server.py) y el [cliente](../../../../04-PracticalImplementation/pagination/client.py) ejecutables usan el SDK oficial.

## ¿Por qué paginar?

Devolver una base de datos o un directorio entero puede agotar la memoria, retrasar la primera
respuesta útil y superar el presupuesto de contexto o de solicitudes de un cliente. Obtén y
procesa una página acotada cada vez.

MCP admite la paginación mediante cursores en `tools/list`, `resources/list`,
`prompts/list` y `resources/templates/list`. Una página contiene entradas y,
si hay otra página, `nextCursor`. El cliente envía ese valor exacto como
`cursor` en la siguiente solicitud. Si `nextCursor` está ausente o es null, finaliza el recorrido.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Ejecuta el ejemplo completo

Desde este directorio, usa Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

El cliente inicia su propio subproceso e imprime los nombres de los doce elementos en JSON.
El conjunto de pruebas cubre este catálogo, un caso de prueba con cursor vacío, el laboratorio de almacenamiento en caché
y el ejemplo práctico de Python.
Busca `"items": ["Item 001", ... "Item 012"]` y
`"supported_versions"` que contengan `2026-07-28`. El JSON exacto se imprime en
una sola línea. Para detenerlo antes, presiona Ctrl+C.

Si PowerShell bloquea la activación, usa directamente el intérprete:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
luego `.\.venv\Scripts\python.exe client.py` y
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` después de
la instalación. Si falla una importación, comprueba que el comando de instalación se haya ejecutado correctamente
en el entorno activo.

**Solución de problemas en Windows:** La detección puede agotar el tiempo de espera incluso con
`PYTHONUNBUFFERED=1`. Si el cliente o las pruebas agotan el tiempo de espera mientras esperan
`server/discover`, comprueba las versiones de Python y `mcp`, registra el error
y no des por sentado que se recorrió el catálogo.

El catálogo es público, inmutable y deliberadamente pequeño: doce recursos
servidos en páginas de cuatro. No demuestra el rendimiento de una base de datos ni
la autorización. Ambos extremos son procesos locales de stdio, no servicios remotos.

## Comprende la implementación

### Devoluciones de llamada del servidor

[server.py](../../../../04-PracticalImplementation/pagination/server.py) usa la devolución de llamada `on_list_resources` del SDK de bajo nivel
porque necesita controlar la paginación explícitamente. Una devolución de llamada es una función que el
SDK invoca cuando llega una solicitud. Esta devolución de llamada recibe parámetros de
paginación y devuelve un `ListResourcesResult`. El SDK añade los detalles del servidor
y las indicaciones de caché: privado significa que el resultado no es para una caché compartida,
y una duración de cero significa que no debe reutilizarse como un resultado nuevo.

El servidor reconoce únicamente los marcadores exactos que puede emitir para la versión
del catálogo `v1`. Nunca convierte una entrada arbitraria en un desplazamiento de lista sin validar.
Un cursor vacío, mal formado, fuera de rango u obsoleto devuelve `-32602`
(`Invalid Params`), en lugar de reiniciar silenciosamente la primera página. Este
servidor nunca emite `""`, así que aquí un cursor vacío simplemente es uno que no emitió.
Otro servidor puede emitir `""` como un cursor real; consulta
[Distinguir un cursor vacío de uno omitido](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` resuelve solo los URI presentes en el mismo catálogo; un elemento
desconocido también devuelve `-32602`.

La representación en cadena de estos marcadores no es una API para clientes. Los clientes
no deben analizarlos, incrementarlos ni inventar sus propios marcadores.

### Recorrido del cliente

[client.py](../../../../04-PracticalImplementation/pagination/client.py) selecciona el protocolo actual y envía
`server/discover` para consultar qué admite el servidor. El SDK también mantiene un
resultado de detección precargado cuando se selecciona una versión. Ese resultado local
por sí solo no demuestra que el servidor haya recibido una solicitud, así que el cliente comprueba y
usa la respuesta real.

El recorrido entonces:

1. Solicita la primera página sin cursor.
2. Procesa las entradas devueltas y lee sus recursos.
3. Devuelve `next_cursor` sin modificarlo.
4. Se detiene solo cuando no existe un cursor siguiente. La comprobación es `cursor is None`, así que
   un cursor de cadena vacía continúa el recorrido.
5. Rechaza un cursor repetido en lugar de entrar en un bucle infinito.

El asistente `iter_pages(client)` de [client.py](../../../../04-PracticalImplementation/pagination/client.py) implementa los pasos 1,
3, 4 y 5, y genera una página cada vez.

Esta pequeña demostración acumula los nombres de doce elementos para que el resultado sea legible.
En conjuntos de datos grandes, procesa o genera cada página dentro del bucle en lugar de
conservar todas las entradas. Limita también el número total de páginas, el tiempo transcurrido y las lecturas
de recursos posteriores según el presupuesto de tu aplicación.

## Distingue un cursor vacío de uno omitido

Una solicitud sin `cursor` pide la primera página. Una solicitud con
`cursor: ""` pide la página que el servidor haya indicado mediante la cadena vacía.
Son solicitudes diferentes, así que trátalas de forma diferente.

La [especificación de paginación](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
dice:

- Los clientes **DEBEN** tratar los cursores como tokens opacos.
- Una cadena vacía es un cursor válido y, por tanto, **NO DEBE** tratarse como el
  final de los resultados.
- Los clientes **DEBERÍAN** tratar un `nextCursor` ausente como el final de los resultados.
- Los cursores no válidos **DEBERÍAN** producir un error con el código `-32602`.
- Los clientes **NO DEBEN** suponer que el tamaño de página es fijo.

La [especificación de almacenamiento en caché](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
añade que los servidores **DEBEN** aplicar el mismo `cacheScope` a todas las páginas de respuesta
de una solicitud de lista determinada.

Práctica: en Python, compara el cursor con `None`. Tanto `if not cursor` como
`if cursor:` tratan `""` como «no hay más páginas», así que el recorrido se detiene antes de tiempo
y descarta silenciosamente el resto de la lista. En TypeScript, compara con
`undefined` en lugar de comprobar su valor de verdad.

Las [pruebas de paginación](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) usan un pequeño
servidor de prueba cuya primera `nextCursor` es `""`. Comprueban cada caso
por separado:

| Prueba | Solicitud | Qué demuestra |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Sin cursor | El servidor devuelve la primera página, y su `nextCursor` es `""`, lo que significa que hay más resultados. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | El servidor devuelve la segunda página, no la primera. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | El recorrido no envía ningún cursor, luego `""` y después `page-3`, devuelve los cinco elementos, y todas las páginas tienen el mismo `ttlMs` y `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Primera página en caché, luego `cursor: ""` | El cliente SDK almacenó en caché solo la página sin cursor. La solicitud `""` aun así llegó al servidor. |

Para comprobar las pruebas por tu cuenta, cambia `if cursor is None` en `iter_pages` a
`if not cursor` y ejecútalas. La prueba del recorrido falla porque solo se obtiene la primera
página. Después, deshaz el cambio.

## Elige una estrategia de cursor

| Datos | Enfoque adecuado | Limitación importante |
| --- | --- | --- |
| Catálogo inmutable | Marcadores exactos con versión | Rechazar versiones obsoletas |
| Tabla cambiante | Clave estable más desempate | Definir el comportamiento de inserciones y eliminaciones |
| Informe de instantánea, fijado en un momento dado | ID de instantánea y última clave | Hacer caducar las instantáneas conservadas |
| Consulta privada | Estado protegido y vinculado al usuario que llama | Volver a autorizar cada página |

Cuando las filas comparten un valor de ordenación, un desempate es un valor único adicional,
como un ID de elemento, que les proporciona un orden coherente.

Opaco no significa cifrado ni imposible de adivinar. Un cursor no es autenticación
ni permiso para leer un elemento. Base64 representa datos como texto y se decodifica fácilmente;
no es cifrado. Base64 por sí solo no proporciona integridad ni
confidencialidad. Para datos sensibles, vincula cualquier estado del cursor al usuario verificado,
la consulta, el orden de clasificación, la versión del conjunto de datos y la caducidad. Rechaza los estados manipulados o
caducados y evita incluir secretos en los cursores.

En bases de datos, aplica la ordenación, el filtrado y los límites de página en el origen de datos.
Cargar todas las filas y luego extraer una sección no resuelve la presión sobre la memoria.
No supongas que el orden de iteración de un directorio es estable entre solicitudes de páginas.

## Valida el comportamiento

Las [pruebas de protocolo](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) usan clientes SDK
y subprocesos reales. Verifican que:

- Las tres páginas están acotadas, ordenadas, completas y no se superponen.
- La última página no tiene cursor de continuación.
- Una solicitud repetida de la primera página es determinista.
- Los cursores no válidos y obsoletos fallan en lugar de devolver una página con apariencia de éxito.
- Los recursos enumerados se pueden leer; los recursos desconocidos fallan.
- Están presentes los tipos de resultado actuales y los campos de caché.

Las [pruebas de paginación](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) comprueban
por separado los cursores omitidos y los de cadena vacía, como se describe en
[Distingue un cursor vacío de uno omitido](#tell-an-empty-cursor-from-an-omitted-one).
Desde este directorio, ejecuta ambos archivos:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Con la [configuración de Inspector CLI](../README.md#inspector-cli-setup), ejecuta:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

El comando de lista de Inspector puede seguir los cursores automáticamente y mostrar las doce
entradas. Usa las pruebas del SDK para inspeccionar las páginas individuales de cuatro entradas.

## Sigue aprendiendo

**Comprobación:** ¿Por qué debe un cliente devolver `nextCursor` sin modificarlo? El servidor
es quien define el significado del marcador; construirlo o cambiarlo puede seleccionar la
página equivocada o producir un error de cursor no válido.

Has recorrido tres páginas acotadas y aprendido que un cursor no es una
concesión de autorización. Vuelve a [implementación práctica](../README.md) o
continúa con [buenas prácticas](../../08-BestPractices/README.md) y
[estudios de caso](../../09-CaseStudy/README.md). Para profundizar en la gestión del contexto,
consulta la lección opcional sobre [ingeniería de contexto](../../05-AdvancedTopics/mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->