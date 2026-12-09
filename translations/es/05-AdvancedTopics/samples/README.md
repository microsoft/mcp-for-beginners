# Ejemplos avanzados ejecutables de MCP

Estos ejemplos se basan en la [especificación de MCP del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, y
`azure-ai-ml` **1.35.2**, con las versiones fijadas completas en
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Las pruebas usan `pytest` **9.2.0**.
Las solicitudes de varios intercambios (MRTR) permiten que un servidor solicite datos antes de que un cliente
reintente una operación con la respuesta.

Sigue la [configuración del módulo](../README.md#run-and-validate) para crear y activar
un entorno virtual. Desde `05-AdvancedTopics`, ejecuta:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Fuente | Lección | Servicio externo |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) y [cliente](../../../../05-AdvancedTopics/samples/advanced_client.py) | Manejadores de contexto, enrutamiento, medios, progreso, recursos, indicaciones, MRTR | Ninguno; datos sintéticos públicos |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | HTTP transmisible sin estado, comprobaciones de Host/Origin | Ninguno; solo operaciones aritméticas, local y sin autenticación |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Adaptador de flujo acotado y limpieza | Ninguno; colas del SDK en proceso |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Sustitución directa del proveedor para Sampling | Implementación de modelo de Foundry configurada |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Trabajo de Azure ML revisado y herramienta de modelo registrado | Espacio de trabajo, trabajo y modelo configurados |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Dos agentes opuestos más un juez sobre evidencia MCP compartida | Cliente de proveedor inyectado |
| [Servidor de búsqueda](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Cuatro herramientas de SerpAPI | Clave de SerpAPI para la ejecución en vivo |
| [Puente de Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Llamadas a funciones de agente aprobadas mediante MCP moderno | Proyecto de Foundry configurado |

Las pruebas simulan proveedores de pago/nube en su límite, nunca como alternativa
de producción. Las pruebas locales no ejercitan Azure/Foundry, SerpAPI ni
intermediarios distribuidos en vivo; estos requieren recursos aprovisionados y credenciales. Ninguna
prueba local satisfactoria supone una autorización ni una afirmación de capacidad en la nube.

La vinculación de identidad del servidor de contexto corresponde al usuario del sistema operativo que lo inicia y es adecuada
solo para stdio local. No lo expongas como un servicio HTTP compartido. Usa el
[ejemplo de OAuth](../mcp-oauth2-demo/README.md) y la
[guía de seguridad](../mcp-security/README.md) para recursos remotos protegidos.

Para consultar las API del SDK subyacentes, mira el
[SDK de Python](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[llamadas a funciones de Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
y el [SDK de Azure ML](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Vuelve al [índice del módulo](../README.md) para elegir una lección y su ejercicio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->