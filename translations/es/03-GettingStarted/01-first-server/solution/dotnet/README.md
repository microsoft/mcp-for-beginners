# Primer servidor de .NET

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) y usa el SDK oficial de C# 2.4.1.

Ejecuta un servidor local de .NET que expone una herramienta de suma.

## Lo que aprenderás

Inicia el servidor mediante stdio e inspecciona su herramienta.

## Requisitos previos

Utiliza el [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Para Inspector 2.18.0, instala [Node.js 26.14.0 LTS](https://nodejs.org/).
Ejecuta los comandos siguientes desde este directorio.
Revisa la [lección del primer servidor](../../README.md).

El SDK gestiona `server/discover`, los metadatos de versión y capacidades por solicitud, y los campos `resultType`. La prueba automatizada fija la versión del protocolo para que no recurra silenciosamente a una negociación inicial anterior.

## -1- Instala las dependencias

```bash
dotnet restore
```

## -2- Ejecuta el ejemplo

```bash
dotnet run
```

El servidor usa el transporte stdio: espera a un cliente en stdin y escribe sus mensajes de registro en stderr. Pulsa `Ctrl+C` para detenerlo.

## -3- Prueba el ejemplo

Inspector inicia su propia instancia del servidor, así que no hace falta mantener en ejecución la del paso 2. Ejecuta el siguiente comando:

Primero compila y luego inicia el servidor compilado para que la restauración de paquetes o la salida de la compilación no interfieran con el protocolo:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Esto debería iniciar un servidor web con una interfaz visual que te permite probar el ejemplo.

Una vez conectado el servidor, prueba a enumerar las herramientas y ejecuta `add` con los argumentos 2 y 4; deberías ver `Sum 6` en el resultado.

### Pruebas en modo CLI

Puedes iniciarlo directamente en modo CLI ejecutando el siguiente comando:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

La lista debería incluir `add` y sus argumentos enteros `a` y `b`. Las respuestas
completas incluyen campos del protocolo como `resultType`, `ttlMs` y
`cacheScope`. También podrían aparecer registros del servidor en stderr.

> [!NOTE]
> El método de C# se llama `Add`, pero el SDK de MCP para C# publica los nombres de las herramientas en snake_case, por lo que la herramienta se llama `add`.

Para invocar una herramienta, escribe:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

El resultado de la herramienta debería contener `Sum 3`.

> [!TIP]
> Obtén más información sobre [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Prueba automatizada del protocolo

Desde una clonación completa del repositorio, sigue [las instrucciones de prueba de .NET](../../../tests/dotnet/README.md). Compilan este servidor y verifican la detección, la enumeración de herramientas, `add` y el rechazo de una versión del protocolo no compatible.

Si tu registro de npm no contiene la versión fijada de Inspector, las
instrucciones de prueba enlazadas explican cómo compilarlo desde el código fuente. Mantén
`--protocol-era modern` para evitar el valor predeterminado heredado de la CLI.

## Solución de problemas

Si Inspector no puede iniciar el servidor, comprueba que `dotnet build` haya finalizado y
que el DLL compilado exista en la ruta indicada arriba.

## Comprueba lo que has aprendido

¿Por qué compilar antes de iniciar Inspector? Iniciar el servidor compilado evita
que la salida de la compilación se introduzca en el flujo del protocolo stdio.

## Resumen

Inspector inicia el servidor y llama a su herramienta de suma mediante stdio.

## Qué sigue

Continúa con [tu primer cliente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->