# Soluciones de servidor MCP por stdio

Esta lección está dirigida a la [especificación de MCP del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Después de la [lección sobre stdio](../README.md), elige una solución. Cada guía explica
sus requisitos previos del entorno de ejecución y cómo ejecutarla. Stdio (entrada y salida estándar)
conecta un cliente a un proceso local. Usa HTTP transmitible para un servidor alojado por separado;
HTTP+SSE heredado está obsoleto.

Elige un entorno de ejecución:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Las soluciones muestran herramientas a través de stdio. Stdio evita un receptor HTTP local,
pero no sustituye una implementación segura de herramientas ni la autorización. Sigue las
instrucciones de cada guía para usar un cliente compatible con el protocolo de destino.

## Qué sigue

Continúa con [HTTP transmitible](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->