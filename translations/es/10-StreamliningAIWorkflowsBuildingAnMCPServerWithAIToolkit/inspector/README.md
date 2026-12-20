# Inspeccionar los servidores del taller

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector es un cliente opcional para enumerar y llamar a las
capacidades. Úsalo con [los laboratorios 2–4](../README.md#learning-path) después de
instalar el entorno de Python del módulo. Necesitas Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git y acceso al repositorio de código fuente y a npm.
Mantén Inspector separado de las dependencias de ejecución de los servidores de Python.
Este procedimiento utiliza el código fuente oficial en la revisión inmutable
`20660ba5501e9a2637f46301782fdb4c595cad7e`, con la etiqueta `2.18.0`.

Esta compilación desde el código fuente evita depender de que el paquete de Inspector correspondiente esté disponible en el registro. Si falla una revisión o instalación de dependencias, resuelve el
problema antes de continuar, en lugar de sustituir Inspector por una versión anterior.
problema antes de continuar, en lugar de sustituir Inspector por una versión anterior.

## Compilar la CLI oficial

Ejecuta desde el directorio del Módulo 10 en PowerShell. Si tu copia local de Windows
se acerca al límite máximo de longitud de ruta, usa una ruta de copia local más corta:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

Se espera `2.18.0`. La revisión del código fuente permanece fija. Las anulaciones explícitas de dependencias locales mantienen la versión fijada e inmutable del código fuente oficial de cross-spawn del taller,
7.1.1, y la versión fijada de shell-quote, y actualizan minimatch. La actualización de bloqueo de alcance limitado
registra la integridad de sus artefactos antes de
; conserva el `npm ci`archivo de bloqueo local resultante. Las instalaciones suprimen los scripts del ciclo de vida; la compilación es
un paso explícito y revisado. No ejecutes
ni relajes las comprobaciones de integridad `npm audit fix` para que la configuración se complete. Si una auditoría falla o no está disponible, hace falta revisarla; no afirmes que está limpia. Usa un registro npm aprobado si no se puede acceder al registro oficial
para que la configuración se complete. Si una auditoría falla o no está disponible, hace falta revisarla; no afirmes que está limpia. Usa un registro npm aprobado si no se puede acceder al registro oficial
para que la configuración se complete. Si una auditoría falla o no está disponible, hace falta revisarla; no afirmes que está limpia. Usa un registro npm aprobado si no se puede acceder al registro oficial
para que la configuración se complete. Si una auditoría falla o no está disponible, hace falta revisarla; no afirmes que está limpia. Usa un registro npm aprobado si no se puede acceder al registro oficial

## Probar los tres laboratorios mediante stdio

Establece `$python` en el [entorno de validación del módulo](../README.md#install-and-test-the-complete-module).
Ejecuta desde el Módulo 10, no desde este `inspector` directorio de documentación:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

La era moderna usa `server/discover`, no `initialize`. Se espera que el resultado del navegador
incluya `MCP browser lesson`, y que el resultado del clima identifique
clima sintético para Seattle. Inspector normaliza los resultados de la CLI y puede omitir el sobre de la capa de transporte; las pruebas del SDK real verifican ese campo sin procesar. El
`resultType: "complete"`; las pruebas del SDK real verifican ese campo sin procesar. El
Git/ejemplo del editor
enumera herramientas intencionalmente sin conceder efectos secundarios. Sus
[pruebas aisladas](../lab4/code/github_mcp_server/README.md#debug-and-test)
ejercitan la clonación real de un accesorio temporal y capturan el inicio del editor.

## Probar Streamable HTTP

Inicia un servidor a la vez con su `http` comando documentado. En otra
terminal, vuelve al Módulo 10 y establece `$inspector` y `$modern` de nuevo; luego
ejecuta:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Repite el proceso con los servidores del navegador, del clima y del editor de/Git. Detén cada servicio
antes de reutilizar su puerto. Inspecciona los encabezados de enrutamiento y los metadatos en las
[pruebas HTTP del SDK real](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); una respuesta HTTP 200 por sí sola
no demuestra la conformidad con el protocolo.

## Interfaz web opcional y depuración visual

La compilación solo de CLI anterior no incluye la interfaz web ni el iniciador. Para compilar esos elementos
desde el mismo código fuente verificado, instala sus subproyectos y ejecuta los scripts de compilación del proyecto original:
desde el mismo código fuente verificado, instala sus subproyectos y ejecuta los scripts de compilación del proyecto original:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Abre la URL local completa que muestra Inspector, incluido cualquier token. Mantén el
token y el proxy en privado, conéctate al punto de conexión de loopback,
enumera las capacidades e invoca la herramienta de prueba. No desactives
la autenticación de Inspector ni expongas públicamente el proxy.

Las anulaciones para la interfaz web son independientes de las anulaciones de la raíz porque npm trata
ese directorio como un proyecto independiente. Si la interfaz opcional no está disponible,
usa los comandos de CLI anteriores. Detén el iniciador y el servidor al terminar.

## Solución de problemas

- Si la revisión del código fuente es diferente, detente y comprueba la etiqueta y la fuente de red.
- Si falla una instalación o auditoría, revisa el error de dependencia o de registro
  indicado; no eludas las comprobaciones.
- Si el cliente no puede conectarse mediante HTTP, comprueba que el servidor esté ejecutándose en la
  URL indicada y que ningún otro proceso esté usando el puerto.

Vuelve al [laboratorio 2](../lab2/README.md), [laboratorio 3](../lab3/README.md), o al
[laboratorio 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->