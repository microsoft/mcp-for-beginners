# Servidor HTTP Streamable de .NET

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) con el SDK oficial de C# 2.4.1.

Ejecuta un servidor de calculadora local mediante Streamable HTTP.

## Lo que aprenderás

Descubre e invoca la herramienta de suma de un servidor HTTP.

## Requisitos previos

Utiliza el [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) y [Node.js 26.14.0 LTS](https://nodejs.org/) (para Inspector 2.18.0).
Ejecuta los comandos siguientes desde este directorio.
Consulta la [lección sobre Streamable HTTP](../../README.md).

El SDK atiende solicitudes sin estado con `server/discover`, metadatos de versión y capacidades por solicitud, y campos `resultType`. Los clientes HTTP actuales envían `Mcp-Method` y, para las llamadas a herramientas, `Mcp-Name`; no hay intercambio de inicialización ni sesión de protocolo.

## -1- Instala las dependencias

```bash
dotnet restore
```

## -2- Ejecuta el ejemplo

```bash
dotnet run
```

De forma predeterminada, el servidor se enlaza a `127.0.0.1:3001` y sirve MCP mediante Streamable
HTTP en `/mcp`. La lista de permitidos de Host predeterminada solo permite nombres y
direcciones de loopback. Se aceptan las solicitudes sin un encabezado `Origin`; el valor proporcionado
de `Origin` debe coincidir exactamente con el esquema y la autoridad de la solicitud. Esta demostración
local no tiene autenticación. Añade HTTPS y autorización, y configura
`AllowedHosts` para el nombre de host de tu implementación antes de exponerla de forma remota.

## -3- Prueba el ejemplo

Abre una terminal aparte antes de ejecutar lo siguiente (asegúrate de que el servidor siga en ejecución).

Con el servidor en ejecución en una terminal, abre otra terminal y ejecuta el siguiente comando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Esto debería iniciar un servidor web con una interfaz visual que te permita probar el ejemplo.

> Selecciona **Streamable HTTP** como tipo de transporte y establece la URL en `http://127.0.0.1:3001/mcp`.

Una vez conectado el servidor:

- intenta enumerar las herramientas y ejecutar `add_numbers` con los argumentos 2 y 4; deberías ver 6 en el resultado.

> [!NOTE]
> El método de C# se llama `AddNumbers`; el SDK de MCP para C# lo publica en snake_case como `add_numbers`.

### Pruebas en modo CLI

Puedes iniciarlo directamente en modo CLI ejecutando el siguiente comando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

La lista debería incluir `add_numbers` con las entradas enteras `a` y `b`. Las respuestas
completas también incluyen `resultType`, `ttlMs` y `cacheScope`.

Para invocar una herramienta, escribe:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

El resultado de la herramienta debería contener `3`.

> [!TIP]
> Obtén más información sobre [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Prueba automatizada del protocolo

Desde un clon completo del repositorio, sigue [las instrucciones de prueba de .NET](../../../tests/dotnet/README.md). La suite comprueba la detección, la enumeración, `add_numbers`, los errores de versión no admitida, los encabezados de metadatos HTTP, la ausencia de sesiones de protocolo y el rechazo de orígenes que no son de confianza, hosts no incluidos en la lista y flujos GET independientes.

Si tu registro de npm no contiene la versión fijada de Inspector, las instrucciones
de prueba enlazadas explican cómo compilarlo desde el código fuente. Mantén
`--protocol-era modern` para evitar el valor predeterminado heredado de la CLI.

## Solución de problemas

Si Inspector no puede conectarse, comprueba que el servidor esté en ejecución en el puerto 3001 y
que hayas seleccionado Streamable HTTP con el endpoint indicado arriba.

## Comprueba lo que has aprendido

¿Esta demostración de loopback autentica a quienes la llaman? No. Añade la autorización
adecuada y controles de implementación antes de ponerla a disposición de forma remota.

## Resumen

El servidor local gestiona las llamadas a la herramienta de calculadora mediante Streamable HTTP.

## Qué sigue

Continúa con [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->