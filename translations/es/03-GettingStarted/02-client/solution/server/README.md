# Servidor de calculadora para el cliente de .NET

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) con el SDK oficial de C# 2.4.1.

Crea el servidor de calculadora que usa el cliente de .NET.

## Lo que aprenderás

Inicia un servidor stdio y conéctalo al cliente complementario.

## Requisitos previos

Usa el [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) y un clon completo del repositorio.
Revisa la [primera lección del cliente](../../README.md).

## Compilar y ejecutar

Desde este directorio:

```shell
dotnet build
dotnet run --no-build
```

El servidor espera solicitudes stdio y registra mensajes en stderr. El SDK se encarga del descubrimiento, los metadatos del protocolo por solicitud y las envolturas de resultados. Su herramienta `add` acepta los argumentos enteros `a` y `b`; `a=2, b=4` devuelve `Sum 6`.

El [cliente básico](../dotnet/README.md) inicia automáticamente el servidor compilado. No dejes otro proceso del servidor en ejecución.

## Pruebas

Desde la raíz del repositorio, sigue [las instrucciones de pruebas de .NET](../../../tests/dotnet/README.md). La suite usa un cliente `2026-07-28` estricto para descubrir el servidor, enumerar y llamar a `add`, y verificar los errores de versión no compatible sin un intercambio de inicialización.

## Solución de problemas

Si el cliente no puede iniciar el servidor, ejecuta `dotnet build` en este directorio
y comprueba que esté seleccionado el SDK de .NET 10.

## Comprueba lo que has aprendido

¿Necesitas un proceso de servidor independiente para el cliente de .NET? No. El cliente
inicia automáticamente el servidor compilado.

## Resumen

El cliente complementario inicia este servidor compilado como un subproceso.

## Qué sigue

Ejecuta el [cliente básico de .NET](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->