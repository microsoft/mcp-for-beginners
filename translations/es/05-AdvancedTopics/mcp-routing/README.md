# Enrutar solicitudes de herramientas MCP

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17** y `mcp` **2.3.0** del módulo
[requirements](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avanzado · Duración estimada: 60–120 minutos**, sin contar la configuración, las descargas
ni el aprovisionamiento en la nube. Completa el [Módulo 09](../../09-CaseStudy/README.md)
y prepara el [entorno de pruebas local](../README.md#run-and-validate).
El enrutamiento elige el destino que gestiona una solicitud.
El control de contrapresión ralentiza o rechaza el trabajo nuevo cuando un servicio alcanza su capacidad.
Una operación idempotente se puede repetir sin causar un efecto adicional.

## Objetivos de aprendizaje

- Implementar el enrutamiento basado en contenido hacia servicios conocidos.
- Distinguir el enrutamiento de la aplicación del enrutamiento por método/nombre HTTP.
- Planificar el balanceo de carga con plazos límite, comprobaciones de estado y control de contrapresión.
- Aplicar la autorización antes de seleccionar un backend.

## Ejecutar el ejemplo

El [servidor avanzado](../../../../05-AdvancedTopics/samples/advanced_server.py) expone la herramienta
`route_query` mediante el SDK oficial de MCP. Su enumeración de temas selecciona
uno de dos backends conocidos, `weather` o `security`, y devuelve tanto texto como
un identificador de origen. Los destinos no admitidos fallan la validación del esquema.

Desde `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

El cliente imprime el descubrimiento del protocolo y los documentos de prueba; no
llama a `route_query`. La prueba llama a esa herramienta con `security` y comprueba que
`source` del resultado sea `security`; también comprueba que se rechace una URL arbitraria.
Espera el resumen de aprobado/reprobado de pytest. Si no se puede importar `mcp`,
activa el entorno en la [configuración del módulo](../README.md#run-and-validate).

El [puente de Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
muestra un modelo que selecciona esta herramienta, con una lista de permitidos explícita y aprobación
antes de que el host realice la llamada. El modelo no puede proporcionar una URL de destino arbitraria
ni cambiar qué herramientas están permitidas.

## Capas de enrutamiento

| Capa | Responsabilidad |
| --- | --- |
| Transporte HTTP de MCP | Asocia `Mcp-Method`/`Mcp-Name` con la operación |
| Política de la aplicación | Comprueba la identidad, los permisos, las entradas y los destinos |
| Enrutador de contenido | Selecciona un backend apto para el tema solicitado |
| Balanceador de carga | Elige una réplica en buen estado dentro del backend autorizado |
| Cliente del proveedor | Limita las solicitudes; usa credenciales específicas del servicio |

Los encabezados de enrutamiento no son afirmaciones de identidad. No uses encabezados generados por el modelo
para eludir la política. Un tema o nombre de documento selecciona contexto, no privilegios.

## Escalar la decisión de forma segura

Usa reglas de enrutamiento explícitas antes de introducir un clasificador basado en modelos.
Mide el error, la latencia y el costo del clasificador con consultas etiquetadas. Si un
clasificador no puede elegir con confianza, devuelve una solicitud explícitamente no admitida
o pide una aclaración mediante una
[solicitud de varios intercambios (MRTR)](../mcp-protocol-features/README.md). En una
MRTR, el servidor pide información y el cliente vuelve a intentarlo con la respuesta.
No envíes datos confidenciales silenciosamente a otro proveedor.

Dentro de un backend autorizado, usa la profundidad de la cola, la latencia y el estado medidos
para el balanceo. Limita la concurrencia y los reintentos; una invocación de herramienta con efectos
externos requiere idempotencia antes de la conmutación por error. Los interruptores de circuito deben informar
que el servicio no está disponible, no devolver resultados inventados.

MCP ya no proporciona una sesión de protocolo para mantener la afinidad. Coloca el estado necesario
entre llamadas en un backend compartido autorizado y pasa un
[identificador emitido por el servidor](../mcp-root-contexts/README.md). El descubrimiento y los catálogos de herramientas
no deben variar según la conexión.

## Ejercicio

Añade un tercer tema a la lista de permitidos y luego prueba su ruta y el rechazo de una
URL arbitraria. Diseña un backend de dos réplicas y especifica su plazo límite,
límite de concurrencia, política de estado y reglas de reintento. El ejemplo local no
mide la carga ni prueba la conmutación por error distribuida; pruébalas en tu
implementación antes de confiar en ellas.

## Comprobación y resumen

¿Puede un modelo seleccionar una URL de backend arbitraria en este ejemplo? No. La herramienta
solo acepta los temas `weather` y `security`. El enrutamiento elige un
destino después de las comprobaciones de política; la elección de enrutamiento en sí no es una autorización.

## Qué sigue

**Anterior:** [contexto explícito](../mcp-root-contexts/README.md) ·
**Siguiente:** [llamar a un modelo directamente](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->