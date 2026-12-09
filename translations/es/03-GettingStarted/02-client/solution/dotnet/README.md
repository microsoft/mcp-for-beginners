# Cliente de calculadora .NET

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) con el SDK oficial de C# 2.4.1.

Ejecuta un cliente que inicia un servidor local de calculadora .NET.

## Lo que aprenderás

Descubre el servidor y llama a su herramienta de suma mediante stdio.

## Requisitos previos

Usa [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Usa un clon completo del repositorio y ejecuta los comandos desde este directorio.
Consulta la [primera lección sobre clientes](../../README.md).

El cliente fija `McpClientOptions.ProtocolVersion` en `2026-07-28`, lo que impide recurrir a una negociación heredada. El SDK descubre el servidor y envía metadatos de versión y capacidades con cada solicitud.

## -1- Compila el servidor

El cliente inicia el servidor compilado desde el proyecto hermano
[server](../server/README.md), así que primero compílalo:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Instala las dependencias

```bash
dotnet restore
```

## -3- Ejecuta el ejemplo

```bash
dotnet run
```

El cliente enumera la herramienta `add` e informa `Result: Sum 4`. Los mensajes del registro
del servidor también pueden aparecer en stderr.

## Prueba automatizada

Desde un clon completo del repositorio, sigue [las instrucciones de pruebas de .NET](../../../tests/dotnet/README.md). El conjunto ejecuta este cliente y comprueba `Result: Sum 4` además de las respuestas del protocolo del servidor.

## Solución de problemas

Si el cliente no puede iniciar el servidor, compila el proyecto hermano `server` como se
indicó arriba y comprueba la versión del SDK. Luego ejecuta el cliente desde este directorio.

## Comprueba lo que has aprendido

¿Por qué compilar primero el servidor? Este cliente inicia el ensamblado compilado del servidor.

## Resumen

El cliente inicia el servidor, descubre su herramienta y la invoca.

## Qué sigue

Continúa con la [lección sobre el cliente LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->