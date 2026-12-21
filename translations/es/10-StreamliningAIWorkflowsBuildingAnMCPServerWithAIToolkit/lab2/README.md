# Laboratorio 2: Conecta un agente de navegador a herramientas MCP modernas

Crea un agente de automatización del navegador que descubra herramientas, navegue por una página con
Playwright y, opcionalmente, envíe los resultados de las herramientas a un modelo de Microsoft Foundry.
Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nivel:** Intermedio. **Duración:** 45–90 minutos, sin contar la configuración, las descargas
ni el aprovisionamiento en la nube.

## Objetivos de aprendizaje

- Distinguir el host del agente, el cliente MCP, el servidor y la API del proveedor del modelo.
- Descubrir las capacidades del servidor sin el protocolo de enlace de inicialización heredado.
- Navegar por una página y extraer el contenido visible con un navegador real sin interfaz gráfica.
- Convertir los esquemas tipados y los resultados de herramientas MCP en mensajes para el proveedor del modelo.
- Limitar los permisos, los costos y los bucles de llamadas a herramientas.

## Requisitos previos

Completa el [Laboratorio 1](../lab1/README.md) y luego instala CPython **3.13.17**.
El ejemplo fija las versiones del SDK de MCP **2.3.0**, Playwright **1.65.2**, el SDK de OpenAI **3.59.0**
y debugpy opcional **1.8.22**. Los comandos de instalación, ambos transportes y las pruebas
están en el [ejemplo ejecutable](code/README.md).

## Cómo funciona la herramienta del navegador

El [servidor del navegador](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) usa el SDK de Python y envuelve
la API de Chromium de Playwright. Playwright controla un navegador desde Python. La
única herramienta del servidor, `inspect_lesson_page`, carga una página incluida en el paquete
mediante la interceptación de solicitudes de Playwright; todas las demás solicitudes del navegador se
cancelan. No se necesita ninguna cuenta, extracción de datos de sitios web, carga de archivos ni modificación
de sitios reales. Este es un adaptador de navegador deliberadamente acotado, no un reemplazo
de todas las herramientas del proyecto MCP externo de Playwright.

## Ejecuta e inspecciona el agente

1. Sigue la [configuración del ejemplo](code/README.md#install-and-run) y ejecuta `agent.py`
   sin `--model`.
2. Busca `MCP 2026-07-28` y `"resultType": "complete"` en la salida.
   El resultado estructurado tiene el título `MCP browser lesson` y tres
   encabezados: `Browser automation with MCP`, `Discover` y `Inspect`.
3. Compara el texto devuelto con [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Cambia el
   texto en tu copia local, vuelve a ejecutar el agente y observa cómo cambia la salida.
   Después, restaura el texto original.

Abre [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). La conexión fija
`mode="2026-07-28"` y envía explícitamente `client.session.send_discover("2026-07-28")`,
luego valida y adopta la respuesta. Un resultado de descubrimiento almacenado en caché o sintético
no constituye evidencia suficiente de una respuesta del servidor.
El SDK incluye la versión del protocolo y las capacidades del cliente en cada solicitud;
no hay protocolo de enlace de inicialización ni sesión de protocolo implícita.

La integración del modelo enumera las herramientas, pasa cada `input_schema` al proveedor,
registra los ID de llamadas a herramientas del asistente, llama a la herramienta elegida y luego devuelve el
resultado estructurado completo en un mensaje de herramienta coincidente. Las herramientas desconocidas y los
argumentos malformados generan errores explícitos. Ocho rondas del modelo limitan el bucle.

## Conecta un modelo o un host visual

La [ruta opcional del modelo](code/README.md#optional-microsoft-foundry-inference)
usa la API `/openai/v1/` de Azure OpenAI en Microsoft Foundry Models. Proporciona tu
propio nombre de implementación mediante `AZURE_OPENAI_DEPLOYMENT`. Ejecutar con `--model`
habilita explícitamente los costos de inferencia; la ejecución predeterminada no lo hace.

Para un host visual de escritorio, inicia `browser_server.py http` y añade una configuración personalizada para
un servidor HTTP Streamable en `http://127.0.0.1:3001/mcp`. Usa
[Inspector 2.18.0](../inspector/README.md) o una versión de Toolkit compatible con
el protocolo actual. No selecciones todas las herramientas de un catálogo externo solo
para que funcione una conexión. Verifica la detección y habilita solo la herramienta necesaria
para este ejercicio.

Si el host sigue enviando `initialize`, no está demostrando la ruta actual
del protocolo de este laboratorio. Usa el cliente Python fijado en lugar de degradar la versión silenciosamente.
Los agentes alojados remotamente en Foundry no pueden acceder a este endpoint de loopback.

## Prueba y reflexiona

Desde el directorio del módulo, usa el [comando completo de prueba](../README.md#install-and-test-the-complete-module).
La prueba del navegador ejecuta Chromium real con el recurso de prueba incluido; las pruebas del proveedor
usan el SDK de OpenAI real con respuestas HTTP tipadas y enrutamiento real de herramientas MCP.
No se utilizan credenciales de nube.

Explica qué límite impide que el contenido de la página se convierta en instrucciones,
por qué esta herramienta no tiene un parámetro de URL arbitrario y en qué se diferencian los campos
`resultType`/`structuredContent` de los mensajes de chat del proveedor.

**Comprobación:** El modelo recibe el texto de la página como datos no confiables de la herramienta, mientras que el
servidor limita la navegación a su página incluida. El resultado MCP describe la
llamada a la herramienta; los mensajes del proveedor contienen la conversación y la respuesta de la herramienta.
Las instrucciones del modelo por sí solas no constituyen un límite de aplicación.

Si falta Chromium, vuelve a ejecutar el comando de instalación del navegador en el entorno
del ejemplo. Para errores de conexión o del proveedor, consulta la
[solución de problemas del ejemplo](code/README.md#troubleshooting).

Has descubierto un servidor e inspeccionado una página acotada. Vuelve a
la [lección anterior: Laboratorio 1](../lab1/README.md) o continúa con
[Laboratorio 3: Crea y depura un servidor meteorológico](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->