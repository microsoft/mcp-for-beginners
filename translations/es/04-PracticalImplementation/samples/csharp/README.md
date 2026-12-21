# Calculadora de C# sobre HTTP

Esta lección está dirigida a la [especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) y usa el SDK oficial de C# 2.4.1.

Use el [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) y un clon completo del repositorio. Un SDK es un conjunto de herramientas y
bibliotecas para crear software. La prueba automatizada comparte un componente auxiliar con
el Módulo 03, por lo que copiar solo este directorio no es suficiente.

Esta es una opción de la [lección de implementación práctica](../../README.md),
estimada en 60–120 minutos, sin contar la configuración y las descargas. Primero completa la
lección del [primer servidor](../../../03-GettingStarted/01-first-server/README.md)
y aprende a ejecutar un proyecto de .NET.
Ejecutarás la calculadora a través de HTTP, llamarás a sus herramientas e identificarás los
controles adicionales necesarios para el acceso remoto.

A diferencia de un servidor iniciado mediante la entrada/salida estándar (`stdio`), este ejemplo
escucha localmente a través de HTTP. Un transporte de red no hace por sí mismo que un servidor
sea seguro para exponerlo de forma remota.

El `src/Calculator` proyecto reutiliza las herramientas aritméticas del ejemplo anterior
y añade `next_five_prime_numbers`. `ModelContextProtocol.AspNetCore`
para gestionar las solicitudes HTTP. Su función auxiliar para comprobar números primos es privada, en lugar de
estar expuesta como herramienta. La herramienta de números primos acepta números iniciales de hasta 1.000.000;
los valores mayores generan un error de herramienta. Las entradas negativas inician la búsqueda en 2.
Cada solicitud comprueba como máximo 1.000 candidatos y admite la cancelación, por lo que
las entradas extremas no pueden provocar una búsqueda ilimitada.

Los proyectos de [Aspire](https://aspire.dev/get-started/what-is-aspire/)
orquestan el servidor local y proporcionan un panel. Aspire no es necesario
para ejecutar la calculadora directamente.

El descubrimiento permite que un cliente conozca las capacidades del servidor. El SDK gestiona
el descubrimiento y las solicitudes independientes: cada solicitud incluye detalles del protocolo y
los encabezados HTTP `Mcp-Method`/`Mcp-Name` requeridos. Un encabezado es información
adjunta a una solicitud HTTP. El protocolo actual no establece una
sesión a nivel de conexión.

## Compilar y probar sin Azure

Desde la raíz del repositorio:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Las pruebas verifican la aritmética y usan un cliente oficial del SDK a través de HTTP de bucle local,
que permanece en tu máquina. Descubren el servidor, enumeran y llaman a todas las
herramientas, y verifican los errores y los encabezados HTTP. También verifican los campos de caché, que
describen si un cliente puede reutilizar un resultado. El servidor no expone
recursos ni prompts.

La suite inicia `Calculator` directamente, luego inicia el AppHost de Aspire y
repite las comprobaciones mediante la dirección HTTP asignada.

Si estás usando un SDK portátil, establece `DOTNET_HOST_PATH` en su ejecutable, `DOTNET_ROOT` en su directorio de instalación y antepón ese directorio a `PATH` del proceso actual. Los procesos secundarios de Aspire invocan `dotnet`; `DOTNET_ROOT` por sí solo no selecciona el ejecutable del SDK. No cambies el `PATH` de todo el equipo.

Resumen esperado:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Para ejecutar solo la calculadora sin Aspire, usa este comando desde este directorio:

```shell
dotnet run --project src/Calculator --launch-profile http
```

La dirección predeterminada es `http://127.0.0.1:5058/mcp`. El servidor solo acepta
nombres de host y direcciones locales configurados. Un encabezado `Origin` identifica el
esquema, el host y el puerto de la página que inició una solicitud del navegador. Una solicitud
puede omitir `Origin`; si lo incluye, debe coincidir con el esquema y la
dirección de la solicitud. Esta es una demostración local sin autenticación. Antes de implementarla de forma remota, agrega
autorización y
una política de origen adecuada. Establece `AllowedHosts` en el nombre de host de tu implementación
en lugar de `*`.

Mantén el terminal abierto mientras pruebas y pulsa Ctrl+C para detener el servidor. Si
el puerto está ocupado, detén el otro proceso o configura un puerto de bucle
local diferente y, luego, usa ese mismo puerto en tu cliente. Si la compilación indica
un error del SDK, consulta `dotnet --list-sdks` para ver el SDK necesario.

## Iniciar el servidor localmente

1. En una terminal, navega al directorio `04-PracticalImplementation/samples/csharp`.
1. Ejecuta el siguiente comando para iniciar el servidor:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   El perfil `http` no necesita un certificado HTTPS. Para usar el perfil predeterminado `https`, primero confía en el certificado de desarrollo de .NET con `dotnet dev-certs https --trust`.

1. Abre el panel de Aspire usando el enlace de inicio de sesión que aparece en la terminal.
   En la lista de **Recursos**, anota la URL del endpoint de `calc-mcp`. El puerto
   puede ser distinto del puerto del servidor independiente.

   ![Captura de pantalla del panel de Aspire que muestra la calculadora en ejecución y su endpoint.](../../../../../translated_images/es/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Probar Streamable HTTP con el Inspector MCP

Usa [Node.js 26.14.0](https://nodejs.org/) y el
[Inspector CLI compilado desde el código fuente](../../README.md#inspector-cli-setup). Con la
calculadora independiente en ejecución, abre un segundo terminal de PowerShell, establece
`INSPECTOR_CLI` como se describe en esa configuración y ejecuta:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

La lista contiene cinco herramientas; la llamada principal devuelve `[11,13,17,19,23]`.
Usa el endpoint real del panel de control y añade `/mcp` si estás probando Aspire
en su lugar. Si la conexión falla, confirma que el servidor esté en ejecución y que el
puerto coincida.

## Probar con GitHub Copilot Chat en VS Code

Con el servidor independiente en ejecución, selecciona el entorno de Copilot en VS Code.
Ejecuta **Chat: Abrir personalizaciones**, selecciona **Servidores MCP** y, luego, **Agregar servidor**.
Elige un servidor HTTP e introduce `http://127.0.0.1:5058/mcp`. Elige el destino
`.mcp.json` de la raíz del espacio de trabajo cuando se ofrezca, o **Global** >
**Copilot Global** para tu configuración personal.

Como alternativa, añade esta entrada al objeto `mcpServers` en la raíz del espacio de trabajo
`.mcp.json` o a la configuración de usuario de Copilot. Conserva las entradas existentes;
consulta la [referencia de configuración](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para conocer las ubicaciones de los archivos y la configuración:

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

El formato `.vscode/mcp.json` más antiguo utiliza el formato `servers` gestionado por el editor para
la compatibilidad local; las definiciones aptas pueden reenviarse a Copilot, pero
el entorno de ejecución de Copilot no lee ese archivo directamente.

En el chat, pide «3 números primos después de 6780» y aprueba la llamada a la herramienta si
se te solicita. Comprueba los valores devueltos: la herramienta devuelve cinco números primos, así que el
asistente debe seleccionar los tres primeros. Si la herramienta no está disponible, confirma
que el servidor está en ejecución y revisa su estado en **Servidores MCP**.
Añadir una configuración por sí solo no confirma que una llamada a la herramienta funcione.
También puedes pedir siete números primos después de 111, o preguntar cómo repartir 24 caramelos
por igual entre tres niños, y revisar qué herramientas utiliza el asistente.

## Considerar la implementación en Azure

Las pruebas locales no realizan despliegues en Azure ni ejecutan llamadas en vivo a la nube. El despliegue
puede generar cargos. Configura la autorización antes de hacer que esta demostración sea accesible públicamente
y verifica por separado el comportamiento en la nube.

El `azure.yaml` incluido describe una implementación de Azure Container Apps, pero
el ejemplo local no proporciona autenticación ni autorización remotas.
No lo publiques tal cual ni uses como propia una URL de implementación de ejemplo. Sigue
la [lista de verificación para implementaciones remotas](../../README.md#secure-a-remote-deployment),
configura y verifica los controles de acceso, y organiza la limpieza de recursos antes del
aprovisionamiento.

## ¿Qué sigue?

**Comprobación:** ¿Una dirección HTTP autoriza a quien llama a usar estas herramientas? No.
HTTP transporta las solicitudes; un servidor accesible de forma remota también necesita
autenticar a quienes llaman y autorizar sus operaciones.

El servidor HTTP expone herramientas aritméticas localmente; HTTP por sí solo no las protege
para usuarios remotos. Vuelve al [ejercicio de la lección](../../README.md#exercise)
o continúa con [las prácticas recomendadas](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->