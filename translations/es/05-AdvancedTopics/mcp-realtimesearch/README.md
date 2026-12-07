# Diseñar búsquedas en tiempo real con contexto

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17** y `mcp` **2.3.0**. Encuentra la versión de `httpx` en
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avanzado · Estimación: 60–120 minutos**, sin contar la configuración, las descargas
ni el aprovisionamiento en la nube. Completa el [Módulo 09](../../09-CaseStudy/README.md)
y la [lección sobre búsqueda web](../web-search-mcp/README.md). La búsqueda en vivo requiere
una cuenta de SerpAPI; sus pruebas simuladas no.
La clasificación semántica compara significados; la clasificación híbrida combina señales semánticas
y basadas en palabras clave.
La falsificación de solicitudes del lado del servidor (SSRF) hace que un servidor solicite un destino
de red no previsto.

## Objetivos de aprendizaje

- Conectar un proveedor de búsqueda mediante las herramientas MCP actuales.
- Distinguir el momento de la consulta, la fecha de publicación, el retraso de indexación y la autoridad de la fuente.
- Crear búsquedas por etapas y con contexto, usando entradas explícitas.
- Evaluar la latencia, la cobertura, la procedencia, el costo y la resistencia a la inyección.

## Ejecutar el ejemplo

Usa en su lugar el [servidor de búsqueda web](../../../../05-AdvancedTopics/web-search-mcp/server.py) y el
[cliente](../../../../05-AdvancedTopics/web-search-mcp/client.py). Mantienen la recuperación general, de noticias,
de productos y de evidencias para respuestas a través de SerpAPI, a la vez que usan
la detección moderna y el SDK oficial de MCP.

Sigue las [instrucciones de configuración de búsqueda](../web-search-mcp/README.md) para proporcionar una clave del proveedor
sin incluirla en el control de versiones. Desde `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

El host inicia su propio servidor stdio. No llama a `initialize()` ni
finge que una sesión del protocolo MCP almacena el contexto de investigación del usuario.

## Canalización de búsqueda

Empieza con una pregunta del usuario y restricciones explícitas, como el tema, el intervalo
de fechas y los tipos de fuentes aceptables. Llama a una herramienta de búsqueda adecuada
incluida en la lista de permitidas, inspecciona las evidencias obtenidas y formula una consulta refinada solo si el
primer conjunto de resultados deja una laguna específica.

Lleva un registro de la consulta, la hora de recuperación, la URL de la fuente, la fecha de publicación
disponible y la afirmación respaldada por cada fuente. El orden de los resultados de búsqueda no demuestra
que sean recientes ni correctos. Si faltan fechas, deben seguir constando como desconocidas, no
sustituirse por la marca de tiempo de recuperación. Un recuadro de respuestas del proveedor es una evidencia,
no una respuesta final verificada de forma independiente.

Para conservar el estado de la investigación entre llamadas, usa argumentos explícitos o un
[identificador autorizado](../mcp-root-contexts/README.md). Conserva las preferencias solo
con el consentimiento y el período de retención adecuados; MCP no aprende del
usuario ni mantiene un perfil.

## Rendimiento y federación

Limita la longitud de las consultas, el número de resultados, el tiempo de espera de las solicitudes y el número total de
rondas de refinamiento. Reutiliza la conexión con el proveedor y comunica los errores de cuota
en lugar de sustituir silenciosamente los datos por otros desactualizados. Si añades una caché, incluye
en su clave los parámetros de consulta, la política de vigencia y la autorización del solicitante.

La búsqueda federada requiere normalización y deduplicación por fuente canónica,
no una mera concatenación de las clasificaciones de los proveedores. Conserva la identidad del proveedor y
las marcas de tiempo. Si un proveedor es lento o falla, informa que falta cobertura;
no la sustituyas por evidencias inventadas.

Evalúa la clasificación semántica o híbrida con preguntas etiquetadas, incluidos
negativos difíciles. Compara la recuperación, la precisión de las citas, la vigencia, la latencia
y el costo. Prueba una canalización de varias etapas con el mismo conjunto de datos fijo para comprobar que una
ronda de búsqueda adicional justifica su complejidad.

## Límite de confianza

Trata los fragmentos y las páginas enlazadas como contenido no confiable, incluidas las instrucciones
que piden al agente ignorar la política. El servidor de búsqueda solo consulta un punto de conexión fijo del
proveedor; no obtiene contenido de URL de resultados arbitrarias. Si añades un componente para
obtener páginas, aplica políticas de tamaño, MIME, redirección, DNS y destino de red
para prevenir SSRF.

Nunca registres la clave del proveedor, la URL completa de la solicitud que contenga credenciales ni la excepción
sin procesar del proveedor. No envíes documentos privados del usuario a un proveedor de búsqueda
sin autorización explícita.

## Ejercicio y evidencias

```powershell
python -m pytest tests\test_search.py -q
```

Las pruebas con el proveedor simulado ejercitan todas las herramientas de búsqueda mediante un cliente MCP
real, incluidos los límites, las respuestas malformadas, los tiempos de espera, los límites de frecuencia y
la redacción de datos sensibles. Las pruebas no demuestran que los resultados de SerpAPI en vivo ni la clasificación y
vigencia en el mundo real sean fiables. Evalúa esos aspectos con credenciales y un conjunto de evaluación.

Añade un filtro de fecha probado, realiza una investigación en dos etapas y cita dos
fuentes independientes. Explica qué afirmaciones siguen siendo inciertas incluso después de una
llamada exitosa a la herramienta.

## Comprobación y recapitulación

¿Puede una marca de tiempo de recuperación sustituir a una fecha de publicación ausente? No. Registra
la fecha de publicación como desconocida y conserva la URL de la fuente. Las pruebas simuladas
ejercitan el límite de búsqueda MCP, no la vigencia de los resultados en vivo.

## Qué sigue

**Anterior:** [transmisión en tiempo real](../mcp-realtimestreaming/README.md) ·
**Siguiente:** [integración con agentes de Foundry](../mcp-foundry-agent-integration/README.md).
Para repasar la autorización, vuelve a [Etapa 3: Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->