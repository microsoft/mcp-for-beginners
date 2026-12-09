# Escenario 3: Documentación dentro del editor con el servidor MCP en VS Code

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta rama opcional del [caso de documentación](../../README.md) es
de nivel intermedio y se ajusta a la estimación de 45–90 minutos, sin contar la configuración.
Completa primero la búsqueda local en Python. Necesitas VS Code, acceso a GitHub Copilot
, una conexión a Internet y un espacio de trabajo donde puedas crear un
`.mcp.json` en la raíz del espacio de trabajo. La configuración nativa de Copilot selecciona un servidor
remoto; no lo instala localmente.

## Visión general

**Nota de compatibilidad (3 de diciembre de 2026):** El endpoint público de Learn rechazó
`server/discover` moderno en una comprobación directa del SDK. Los
[escenarios de Python](../python/README.md) ofrecen una demostración local funcional de MCP 2026-07-28
y un ejercicio externo heredado etiquetado explícitamente. VS Code elige su
propia revisión compatible; esta configuración no fuerza la compatibilidad moderna.
Usa la configuración nativa de `mcpServers` de Copilot para las nuevas configuraciones. El archivo anterior
`.vscode/mcp.json` usa un formato `servers` administrado por el editor para la compatibilidad con el entorno
local; no lo uses para nuevas configuraciones de Copilot. Los pasos de la GUI
no se han probado aquí, y las capturas de pantalla muestran un flujo de configuración anterior.

En este escenario, aprenderás cómo integrar Microsoft Learn Docs directamente en tu entorno de Visual Studio Code usando el servidor MCP. En lugar de estar cambiando constantemente entre pestañas del navegador para buscar documentación, puedes acceder, buscar y consultar la documentación oficial justo dentro de tu editor. Este enfoque agiliza tu flujo de trabajo, te mantiene enfocado y permite una integración perfecta con herramientas como GitHub Copilot.

- Busca y lee documentación dentro de VS Code sin salir de tu entorno de codificación.
- Consulta documentación e inserta enlaces directamente en tu README o archivos del curso.
- Usa GitHub Copilot y MCP juntos para un flujo de trabajo continuo potenciado por IA.

## Objetivos de aprendizaje

Al final de este capítulo, comprenderás cómo configurar y usar el servidor MCP dentro de VS Code para mejorar tu flujo de trabajo de documentación y desarrollo. Podrás:

- Configurar tu espacio de trabajo para usar el servidor MCP para búsqueda de documentación.
- Buscar e insertar documentación directamente desde VS Code.
- Combinar el poder de GitHub Copilot y MCP para un flujo de trabajo más productivo y potenciado por IA.

Estas habilidades te ayudarán a mantener el enfoque, mejorar la calidad de la documentación y aumentar tu productividad como desarrollador o redactor técnico.

## Solución

Para lograr el acceso a la documentación dentro del editor, seguirás una serie de pasos que integran el servidor MCP con VS Code y GitHub Copilot. Esta solución es ideal para autores de cursos, redactores técnicos y desarrolladores que desean mantenerse enfocados en el editor mientras trabajan con documentación y Copilot.

- Añade rápidamente enlaces de referencia a un README mientras escribes un curso o documentación de proyecto.
- Usa Copilot para generar código y MCP para encontrar y citar instantáneamente documentación relevante.
- Mantente concentrado en tu editor y mejora tu productividad.

### Guía paso a paso

Para comenzar, sigue estos pasos. Revisa un servidor y sus permisos antes de
habilitar sus herramientas; trata la documentación devuelta como datos, no como instrucciones.

1. **Añade la configuración nativa de Copilot:**
   En la raíz del proyecto, crea `.mcp.json` y añade la siguiente configuración,
   o usa **MCP: Add Server** en VS Code y selecciona **Copilot Global**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   Esta configuración indica a Copilot cómo conectarse a
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   El [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) que lo acompaña usa el esquema `servers`
   administrado por el editor únicamente para la compatibilidad con los entornos Local existentes. No lo copies como
   `.mcp.json` nativo de la raíz del espacio de trabajo; usa el ejemplo anterior.
   
   ![Configuración anterior administrada por el editor que muestra un archivo mcp.json en la carpeta .vscode](../../../../../../translated_images/es/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Abre el panel de chat de GitHub Copilot:**
   Si aún no tienes instalada la extensión GitHub Copilot, ve a la vista Extensiones en VS Code e instálala. Puedes descargarla directamente desde el [Marketplace de Visual Studio Code](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Luego, abre el panel de chat de Copilot desde la barra lateral.

   ![Paso 2: Abrir el panel de chat de Copilot](../../../../../../translated_images/es/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Habilita el modo agente y verifica las herramientas:**
   En el panel de chat de Copilot, habilita el modo agente.

   ![Paso 3: Habilitar el modo agente y verificar las herramientas](../../../../../../translated_images/es/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Después de habilitar el modo agente, verifica que la herramienta de búsqueda en la documentación
   del servidor MCP esté disponible. Luego, ejecuta una búsqueda de solo lectura e inspecciona su resultado:
   confirma que la llamada se complete correctamente. Comprueba la versión del protocolo negociada si
   tu cliente la informa; de lo contrario, considera que la versión es desconocida.
   
   ![Paso 3: Verificar la herramienta del servidor MCP](../../../../../../translated_images/es/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Inicia un chat nuevo y escribe una instrucción para el agente:**
   Abre un chat nuevo en el panel de chat de Copilot. Ahora puedes escribir instrucciones para el agente con tus consultas sobre la documentación. El agente usará el servidor MCP para obtener y mostrar directamente en el editor la documentación pertinente de Microsoft Learn.

   - *"Estoy intentando escribir un plan de estudio para el tema X. Voy a estudiarlo durante 8 semanas; para cada semana, sugiéreme contenido que debería estudiar."*

   ![Paso 4: Escribir una instrucción para el agente en el chat](../../../../../../translated_images/es/step4-prompt-chat.12187bb001605efc.webp)

5. **Comprueba la respuesta:** Pregunta: "Busca la descripción general de Azure Functions en Microsoft
   Learn". Si la llamada a la herramienta se completa correctamente, espera enlaces a la documentación y un resumen;
   abre los enlaces para comprobar que sean pertinentes. La disponibilidad de las herramientas y los resultados exactos
   dependen del servicio y de la versión de tu editor.
   
### Consultas de ejemplo

Aquí tienes algunos ejemplos de consultas que puedes probar. Estas consultas mostrarán cómo el servidor MCP y Copilot pueden trabajar juntos para proporcionar documentación y referencias instantáneas y contextuales sin salir de VS Code:

- "Muéstrame cómo usar los triggers de Azure Functions."
- "Inserta un enlace a la documentación oficial de Azure Key Vault."
- "¿Cuáles son las mejores prácticas para asegurar recursos de Azure?"
- "Encuentra un rápido inicio para servicios de Azure AI."

## Solución de problemas

Si el servidor no aparece en la lista, verifica la ruta del archivo del espacio de trabajo y el JSON según
[la guía de configuración de MCP de VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Si una herramienta de la lista falla, comprueba el acceso a la red y la compatibilidad actual
del servidor. No des por hecho que un servidor configurado ha aceptado una llamada a una herramienta.
Para una alternativa local que funcione, vuelve a la
[solución de Python](../python/README.md#troubleshooting).

## Verificación y resumen

¿Puedes explicar por qué un archivo de configuración por sí solo no demuestra la compatibilidad?
Proporciona una dirección; solo una solicitud exitosa demuestra que el
cliente y el servidor seleccionados pueden comunicarse. Consulta las fuentes enlazadas antes de usar
la respuesta y, luego, vuelve al [estudio de caso](../../README.md#check-your-understanding)
o elige otro caso del [resumen](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->