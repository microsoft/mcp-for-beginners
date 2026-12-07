# Devolver contenido multimodal de MCP

Esta lección está basada en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17** y `mcp` **2.3.0**, fijados en
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avanzado · Duración estimada: 60–120 minutos**, sin contar la configuración, las descargas
ni el aprovisionamiento en la nube. Completa el [Módulo 09](../../09-CaseStudy/README.md),
y luego prepara el [entorno de pruebas local](../README.md#run-and-validate).
El contenido multimodal combina formatos como texto, imágenes y audio.
Un tipo MIME identifica un formato de contenido, como `image/png`.
La falsificación de solicitudes del lado del servidor (SSRF) hace que un servidor obtenga contenido de un
destino de red no previsto.
La modulación por impulsos codificados (PCM) representa el sonido como una serie de muestras digitales.

## Objetivos de aprendizaje

- Distinguir el transporte de imágenes/audio del análisis o la generación mediante modelos.
- Devolver varios bloques de contenido tipado desde una herramienta.
- Conservar los tipos MIME y validar el tamaño y la procedencia de la carga útil.
- Diseñar una alternativa textual accesible para la salida no textual.

## Ejecutar el ejemplo

La herramienta `media_preview` de [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
devuelve un `CallToolResult` real que contiene texto, un PNG codificado en base64 y
un breve WAV PCM. El SDK serializa `mimeType` y el campo
`resultType: "complete"` obligatorio.

El contenido multimedia es explícitamente **sintético**: una imagen de un píxel y 0,1 segundos de
silencio. No pretende afirmar que haya comprensión de imágenes, reconocimiento de voz ni generación en directo por parte del
proveedor. El texto adjunto describe exactamente lo que se devolvió.

Desde `05-AdvancedTopics`, ejecuta:

```powershell
python -m pytest tests\test_advanced.py -q
```

El cliente del SDK oficial llama a la herramienta; la prueba decodifica la imagen
y el WAV devueltos, verifica la firma PNG y lee el número de tramas de audio. Para explorar
el servidor de forma interactiva, configura tu host MCP para iniciar
`samples\advanced_server.py` con el mismo entorno de Python.
Espera el resumen de aprobado o fallido de pytest; una prueba aprobada confirma las cargas útiles de este
recurso de prueba, no que un modelo las comprenda. Si no se puede importar `mcp`,
activa el entorno según las instrucciones de [configuración del módulo](../README.md#run-and-validate).

## Límites del análisis y la generación

Los bloques de contenido de MCP transportan datos tipados. Un proveedor aún debe realizar el análisis de imágenes,
la transcripción o la síntesis. Usa un despliegue configurado que
admita la modalidad y su API documentada. No des por sentado que cualquier modelo de chat o
de Responses admite la generación de audio o imágenes.

La [lección sobre proveedores directos](../mcp-sampling/README.md) demuestra el aislamiento de credenciales
y la inyección de proveedores con una herramienta de generación de texto probada. Aplica
esos límites al añadir un proveedor multimedia: prueba la forma exacta de la solicitud,
las capacidades del modelo/despliegue, la conversión de la respuesta y la ruta de error. El ejemplo local
no ejercita el análisis ni la generación en directo de imágenes o audio; estos
requieren un proveedor configurado.

## Seguridad y facilidad de uso

Permite únicamente los tipos MIME admitidos y decodifica/valida las cargas útiles antes de procesarlas.
Establece límites para el tamaño codificado, las dimensiones decodificadas, la duración del audio y el coste del proveedor.
No cargues rutas arbitrarias ni sigas URL de contenido multimedia proporcionadas por el modelo sin
autorización y controles contra SSRF. Analiza los códecs no confiables o aísla su procesamiento según lo requiera
tu despliegue.

Trata el texto incrustado y el habla transcrita como entradas no confiables. Pueden contener
instrucciones, pero estas no anulan las políticas de la aplicación.
Mantén el contenido multimedia sensible fuera de los registros y obtén consentimiento antes de enviarlo a un
proveedor externo. Devuelve una alternativa textual significativa y conserva la atribución
de la fuente y las marcas de tiempo, cuando corresponda.

## Ejercicio

Sustituye la imagen sintética por un archivo de prueba local incluido en la lista de permitidos. Añade un límite de
tamaño y pruebas para una carga útil y un tipo MIME no válidos. Luego diseña una
herramienta de transcripción respaldada por un proveedor, con requisitos explícitos de conservación de datos y aprobación;
no la etiquetes como verificada hasta que pruebes la API en directo.

## Verificación y recapitulación

¿Recibir un bloque de contenido PNG significa que un modelo interpretó la imagen? No.
MCP transporta el contenido tipado; un modelo o proveedor independiente realiza
el análisis. El recurso de prueba contiene un píxel sintético, silencio y una
alternativa textual que los describe.

## Qué sigue

**Anterior:** [integración](../mcp-integration/README.md) ·
**Siguiente:** [contexto explícito](../mcp-root-contexts/README.md).
Para repasar la autorización, vuelve a la [lección de OAuth de la Etapa 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->