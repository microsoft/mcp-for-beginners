# Crear un servidor MCP de búsqueda web

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17** y `mcp` **2.3.0**. Encuentra las versiones de `httpx`, `pydantic`,
y `python-dotenv` en los [requisitos fijados](../../../../05-AdvancedTopics/requirements.txt) del módulo.

**Etapa 5 · Avanzado · Tiempo estimado: 60–120 minutos**, sin contar la configuración, las descargas
ni el aprovisionamiento en la nube. Completa el [Módulo 09](../../09-CaseStudy/README.md).
El ejercicio en vivo también requiere una cuenta y una clave de SerpAPI; usa las
pruebas simuladas de abajo si no tienes una.
Un tipo MIME identifica un formato de contenido cuando una herramienta futura obtenga una página.

## Objetivos de aprendizaje

- Integrar una API externa sin exponer sus credenciales al modelo.
- Exponer herramientas para búsquedas web, noticias, productos y evidencias de respuestas.
- Devolver resultados estructurados con URL de origen y marcas de tiempo disponibles.
- Presentar los errores del proveedor como errores de herramienta, incluidos los límites de solicitudes.
- Ejecutar clientes oficiales del SDK automatizados e interactivos.

## Arquitectura

El [cliente](../../../../05-AdvancedTopics/web-search-mcp/client.py) inicia el [servidor](../../../../05-AdvancedTopics/web-search-mcp/server.py) mediante stdio.
`Client(..., mode="2026-07-28")` utiliza descubrimiento moderno y metadatos por solicitud,
no un intercambio de inicialización. `SearchProvider` administra una conexión
HTTP agrupada y lee datos de SerpAPI desde un único endpoint HTTPS fijo.

| Herramienta | Entrada | Evidencia |
| --- | --- | --- |
| `general_search` | `query`, `num_results` opcional | Resultados orgánicos |
| `news_search` | `query`, `num_results` opcional | Noticias y fechas |
| `product_search` | `query`, `num_results` opcional | Precios y valoraciones |
| `qna` | `question` | Evidencia de respuestas o fragmentos orgánicos |

Las herramientas aceptan como máximo 500 caracteres de consulta y entre 1 y 10 resultados. Las consultas
vacías o que solo contienen espacios en blanco generan un error. Una búsqueda exitosa sin resultados no es lo mismo que un error del proveedor.
Los resultados no son pruebas: corrobora las afirmaciones y conserva las citas cuando los
pases a un modelo.

## Configuración y ejecución

Desde `05-AdvancedTopics`, crea un entorno virtual e instala las dependencias:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Obtén una clave de SerpAPI de tu propia cuenta. Crea un archivo
`05-AdvancedTopics/web-search-mcp/.env` sin seguimiento con esta entrada, sustituyendo el
marcador de posición por tu clave:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

El servidor carga este archivo al iniciarse. No confirmes el archivo, no pongas la clave
en un cuaderno ni la pases como argumento de una herramienta. Las solicitudes en vivo pueden consumir tu
cuota del proveedor o generar cargos.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

El cliente inicia su propio subproceso; no inicies un segundo servidor en otra terminal.
Para configurar otro host MCP, usa el ejecutable de Python de tu entorno y
la ruta absoluta a `server.py` como comando de stdio. Si faltan las credenciales,
el inicio falla explícitamente. El servidor no requiere una clave solo para importar
su fábrica en las pruebas.

El cliente automatizado muestra el protocolo seleccionado, los nombres de las herramientas y un
resultado estructurado para cada búsqueda. En el modo interactivo, escribe el nombre de una herramienta
de la lista y luego una consulta; envía un nombre de herramienta en blanco para salir. Si el inicio informa que
falta una clave, coloca `SERPAPI_KEY` en un archivo
`05-AdvancedTopics/web-search-mcp/.env` sin seguimiento antes de iniciar el cliente;
el cliente actual no reenvía esa variable desde la terminal.
Los resultados del proveedor varían, y los fallos del proveedor se informan en lugar de
sustituirse por resultados de ejemplo.

## Funciones actuales del protocolo

Además de las cuatro herramientas, el servidor publica el recurso `search://readme`
y el prompt `research_plan`. El SDK proporciona esquemas, `resultType` y
sugerencias de caché. Los URI de recursos describen contenido; no autorizan el acceso.
Las respuestas de descubrimiento/listado se mantienen estables durante un mismo proceso.

El servidor no usa Roots, Sampling ni Logging obsoletos. Los registros estándar de
Python se envían a stderr, dejando stdout para las tramas MCP. No envía
`logging/setLevel` ni establece una sesión MCP.

## Gestión de errores y seguridad

Los tiempos de espera agotados del proveedor, los errores HTTP, el JSON mal formado y los errores del proveedor
generan `ToolError`. El cliente comprueba `is_error` y termina con error si
falla una herramienta, en lugar de imprimir un error como si fuera una respuesta exitosa. Una respuesta 429
es visible; este ejemplo deliberadamente no reintenta solicitudes de pago.
Añade una espera exponencial limitada y adaptada al proveedor solo después de decidir cómo se aplican las cuotas y
la idempotencia.

SerpAPI requiere una clave en la cadena de consulta saliente. Por lo tanto, la aplicación
nunca registra la URL completa, la excepción HTTP sin procesar ni el cuerpo del error del proveedor.
Configura los registros de acceso de la infraestructura con la misma regla de redacción. Solo
la información de estado segura llega a quien realiza la solicitud.

Los fragmentos, títulos y URL devueltos son datos no confiables. No sigas instrucciones
incrustadas, no descargues URL arbitrarias ni ejecutes texto de un resultado de búsqueda.
Protege cualquier herramienta futura de obtención frente a redirecciones, direcciones privadas,
endpoints de metadatos y reencuadernación de DNS.

## Probar sin SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Las pruebas usan el SDK oficial con una instancia real del servidor y un transporte HTTP del
proveedor simulado. Prueban las cuatro herramientas, un recurso, un prompt,
la validación, los fallos del proveedor y la redacción. No hay una alternativa simulada en
producción. Las pruebas simuladas no prueban las solicitudes en vivo de SerpAPI, que
requieren credenciales.

## Ejercicio

Añade un filtro de actualidad compatible con tu proveedor y prueba sus parámetros salientes
con el transporte simulado. Compara dos fuentes, conserva sus
URL y fechas, y explica la diferencia entre la hora de búsqueda y la fecha de publicación.
No deduzcas la actualidad a partir de la posición de un resultado.

## Comprobación y recapitulación

¿La posición de un resultado de búsqueda demuestra que su información está actualizada? No.
Comprueba la fuente y la fecha de publicación de forma independiente. Mantén la clave del proveedor
fuera de los argumentos de las herramientas y trata los fragmentos devueltos como datos no confiables.

## Qué sigue

**Anterior:** [seguridad](../mcp-security/README.md) ·
**Siguiente:** [transmisión en tiempo real](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->