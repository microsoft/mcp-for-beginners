# Razonamiento multiagente adversarial con MCP

Esta lección se basa en la [especificación de MCP del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17**, `mcp` **2.3.0** y `openai` **3.44.0**, fijados en
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avanzado · Tiempo estimado: 60–120 minutos**, sin contar la configuración, las descargas
ni el aprovisionamiento en la nube. Completa el [Módulo 09](../../09-CaseStudy/README.md)
y prepara el [entorno de pruebas local](../README.md#run-and-validate).
Aquí, adversarial significa que los agentes consideran deliberadamente argumentos opuestos;
no les da permiso para eludir las salvaguardas de las herramientas.
Una línea base es un enfoque de comparación, como responder las mismas preguntas
con un solo agente, con el que evalúas el debate.

## Objetivos de aprendizaje

- Asigna a agentes independientes roles de razonamiento opuestos sobre evidencia MCP compartida.
- Conserva la procedencia y mantén separada la conversación de cada agente.
- Añade una etapa de evaluación acotada que informe la incertidumbre.
- Distingue el acuerdo en el debate de la veracidad y aplica centralmente la política de herramientas.

## Explora el ejemplo

La [función de debate](../../../../05-AdvancedTopics/samples/debate.py) usa el SDK actual del proveedor y un
`Client` oficial de MCP. Recupera la misma evidencia de solo lectura mediante
`route_query` y luego la envía a dos llamadas independientes de Responses:

| Rol | Instrucción |
| --- | --- |
| A favor | Argumenta a favor de la afirmación, citando la fuente y la incertidumbre |
| En contra | Argumenta en contra de la afirmación usando la misma evidencia |
| Evaluador | Compara ambos argumentos con la evidencia; el acuerdo no es una prueba |

`asyncio.TaskGroup` limita las dos tareas de argumentación paralelas y cancela la
tarea hermana si una falla. Una tercera llamada independiente al proveedor evalúa los resultados.
Cada argumento tiene un límite de salida de 400 tokens; el evaluador, de 500 tokens.
No hay creación recursiva de agentes ni un ciclo de debate sin límites.

La evidencia procede del accesorio sintético explícito de
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). No se presenta como
información meteorológica en tiempo real ni como sustituto en caso de fallo del proveedor. Para un ejercicio
de investigación en vivo, sustitúyelo deliberadamente por el
[servidor de búsqueda probado](../web-search-mcp/README.md), conservando las URL y las fechas.

## Ejecuta y prueba

Desde `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

La prueba llama a `debate` con un cliente MCP moderno real y un proveedor simulado.
Comprueba la evidencia compartida, los roles opuestos, las llamadas distintas,
la entrada del evaluador, los límites de salida y la gestión de errores. El
[puente de Foundry](../mcp-foundry-agent-integration/README.md) proporciona el patrón de
implementación y credenciales para una aplicación anfitriona en vivo.

Para invocar el debate desde ese anfitrión, proporciona el cliente del proveedor configurado,
`Client(..., mode="2026-07-28")`, el nombre de la implementación y una afirmación acotada.
Mantén las credenciales del proveedor fuera de las instrucciones y los argumentos de las herramientas.
Las pruebas locales no ejercitan debates en vivo con modelos ni demuestran mejoras
de calidad ni el comportamiento de facturación en la nube. Evaluarlos requiere credenciales
y un conjunto de datos de evaluación.

## Límites y seguridad

Dos agentes pueden compartir la misma premisa falsa. Un evaluador puede preferir una prosa fluida
a la evidencia. Evalúa el patrón frente a una línea base de un solo agente con
preguntas de respuesta conocida, comprobaciones de citas y revisión humana. Mide la latencia y el costo
adicionales, así como la tasa de errores.

El acceso a las herramientas sigue siendo una decisión de política del anfitrión/servidor. Los roles opuestos no conceden
permiso para ejecutar código, explorar recursos privados ni eludir aprobaciones.
Este ejemplo no expone deliberadamente ninguna herramienta de ejecución arbitraria de código.
El texto recuperado sigue siendo información no confiable, aunque ambos agentes lo citen.

MCP no tiene una sesión de protocolo que comparta implícitamente el historial de los agentes. Esta
función envía un conjunto explícito de evidencia a llamadas independientes al proveedor.
Si conservas artefactos del debate, vincula los identificadores al principal autenticado,
limita la retención y vuelve a autorizar las lecturas.

## Ejercicio

Crea un pequeño conjunto de evaluación con afirmaciones ambiguas y falsas. Compara
los resultados de un solo agente, del debate y de la revisión humana. Añade un caso de fallo del proveedor
y confirma que la aplicación informa del fallo en lugar de inventar un
argumento o declarar consenso.

## Comprobación y resumen

Si ambos agentes están de acuerdo, ¿queda demostrada la afirmación? No. Pueden compartir una premisa falsa
o evidencia engañosa. Comprueba las fuentes de forma independiente y compara el debate
con una línea base; el anfitrión sigue aplicando los mismos permisos de herramientas.

## Qué sigue

**Anterior:** [funciones del protocolo](../mcp-protocol-features/README.md) ·
**Siguiente:** vuelve al [índice de temas avanzados](../README.md) para elegir otro tema.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->