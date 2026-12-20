# Laboratorios de bases de datos y recuperación de MCP

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta ruta opcional y avanzada sigue al módulo 10 y aplica conceptos anteriores de MCP
a un escenario minorista. Crea un servidor de análisis minorista de solo lectura con PostgreSQL,
seguridad a nivel de fila (RLS), y recuperación de productos mediante Azure OpenAI en Microsoft
Foundry. Usa **CPython 3.13.17**, **mcp 2.3.0**, y, opcionalmente,
**MCP Inspector 2.18.0**.
Las [dependencias fijadas](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) y
[la solución ejecutable](./solution/README.md) forman parte de este plan de estudios.
Generación aumentada por recuperación (RAG) utiliza datos recuperados para fundamentar la respuesta de un modelo.
Una solicitud de varios viajes de ida y vuelta (MRTR) permite que un servidor solicite a un cliente
la información que falta antes de completar una operación.

## Elige tu próximo laboratorio

Estos 13 laboratorios usan una aplicación compartida; no son servidores independientes. Calcula
entre 45 y 90 minutos por laboratorio, sin incluir la configuración, las descargas ni el aprovisionamiento en la nube.
Los primeros laboratorios explican el diseño; los posteriores se basan en la configuración y el trabajo con la base de datos.
Los ejercicios de nube y host son opcionales y requieren servicios adicionales.
Esta muestra didáctica no es una certificación de producción.

| Lección | Enfoque | Código fuente o ejercicio |
| --- | --- | --- |
| [00 Introducción](./00-Introduction/README.md) | Ventajas de MCP, requisitos minoristas, arquitectura, patrones empresariales, tecnologías | Caso de negocio y límites de confianza |
| [01 Arquitectura](./01-Architecture/README.md) | Capas, multitenencia, agrupación, ciclo de vida de recursos, errores y compensaciones | `server.py`, `retail.py`, `schema.sql` |
| [02 Seguridad](./02-Security/README.md) | RLS, identidad de Azure, autorización, auditoría, pruebas y respuesta a amenazas | Comprobaciones de principales, contexto local a la transacción, diseño actual de autorización HTTP |
| [03 Configuración](./03-Setup/README.md) | Herramientas, aprovisionamiento de Azure, contenedores, conectividad, solución de problemas, flujo de trabajo | Primero, configuración sin conexión; servicios opcionales bajo el control del operador |
| [04 Base de datos](./04-Database/README.md) | Esquema minorista, pgvector, RLS, datos sintéticos, rendimiento, copia de seguridad y recuperación | `schema.sql`, `seed.sql`, verificación de una base de datos real |
| [05 Servidor](./05-MCP-Server/README.md) | Servidor del SDK, agrupación, introspección, ejecución de consultas, contexto, estado, pruebas locales | `MCPServer` oficial, detección, composición de stdio |
| [06 Herramientas](./06-Tools/README.md) | Validación, consultas seguras, introspección, análisis, errores, optimización | Cinco herramientas enrutadas y selección de almacén mediante MRTR |
| [07 Búsqueda](./07-Semantic-Search/README.md) | Inserciones vectoriales, pgvector, búsqueda semántica/híbrida, optimización, recomendaciones | Adaptador de proveedor, ingesta, clasificación y herramientas de recomendación |
| [08 Pruebas](./08-Testing/README.md) | Pruebas unitarias/de integración, depuración, carga realista, supervisión, CI | Pruebas sin conexión del SDK/protocolo, además de una prueba RLS en vivo opcional |
| [09 VS Code](./09-VS-Code/README.md) | Configuración del host, chat, depuración, indicaciones, espacio de trabajo y varios servidores | Configuración actual de stdio y argumentos de solicitud explícitos |
| [10 Implementación](./10-Deployment/README.md) | Contenedor de varias etapas, Container Apps, redes, alta disponibilidad de PostgreSQL, CI/CD, escalado, supervisión | Contenedor de stdio y ejercicio de implementación remota con control de acceso; [laboratorio de dos réplicas](./10-Deployment/two-replicas/README.md) optativo |
| [11 Supervisión](./11-Monitoring/README.md) | Application Insights, registros, métricas, alertas, paneles, manuales operativos | Telemetría local y ejercicios opcionales de observabilidad en la nube |
| [12 Prácticas recomendadas](./12-Best-Practices/README.md) | Rendimiento, refuerzo de seguridad, escalado, operaciones, costos, comunidad | Proyecto final medible y criterios de aceptación para producción |

## Empieza aquí

**Recorrido anterior:** [módulo 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Si ya tienes experiencia equivalente ejecutando un servidor y un cliente MCP,
continúa con esta etapa opcional. Es útil tener conocimientos de Python, terminal, SQL
básico y variables de entorno.
Lee [la introducción](./00-Introduction/README.md) y luego sigue los laboratorios
en orden. Empieza con las [pruebas sin conexión](./solution/README.md#run-without-external-services)
antes de aprovisionar nada. Se requieren Python y las descargas de dependencias;
Azure, PostgreSQL, Docker y VS Code no son necesarios para las pruebas sin conexión.

La aplicación expone operaciones de lectura con nombre y parametrizadas, en lugar de
permitir consultas SQL sin restricciones escritas por el modelo. La lección sobre consultas seguras también cubre la introspección y
el análisis sin sugerir que un filtro de palabras clave SQL sea un límite de seguridad.
La selección del almacén es explícita en cada llamada; si no se especifica ninguna selección, se usa una
solicitud de múltiples viajes de ida y vuelta (MRTR), no el estado de la conexión.

## Elige las comprobaciones adecuadas

Las pruebas sin conexión ejercitan el **SDK oficial real**, la detección, stdio JSON-RPC,
`resultType` obligatorio, el rechazo de versiones, las cinco herramientas, MRTR, la validación de argumentos,
el registro de operaciones en stderr y los límites inyectados de la base de datos y del proveedor.
**No** demuestran RLS de PostgreSQL, la calidad de clasificación de pgvector, la identidad de Azure,
la disponibilidad de la implementación de Foundry, la interoperabilidad con VS Code, las compilaciones de contenedores
ni la infraestructura de Azure.

La prueba de base de datos en vivo se ejecuta solo cuando `TEST_DATABASE_URL` identifica una base de datos de laboratorio ya
aprovisionada, con datos cargados y desechable. Sin esa configuración, pytest
omite la prueba en vivo; usa una base de datos real para comprobar RLS. El comando de prueba predeterminado
no implementa recursos en la nube, no inicia Docker ni genera cargos en la nube.

## Referencias oficiales

- [Registro de cambios de revisiones](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [SDK de Python 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Prácticas recomendadas de seguridad](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Comunidad MCP](https://modelcontextprotocol.io/community/communication)

Después del proyecto final, continúa con el [módulo 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->