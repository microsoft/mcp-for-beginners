# Servidor MCP de flujo de trabajo de GitHub

Aprende autorización explícita para clonar repositorios Git e iniciar editores.
Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa CPython **3.13.17**, el SDK de MCP **2.3.0**, debugpy **1.8.22** opcional,
e Inspector **2.17.0** opcional. Estas herramientas didácticas locales no son un
servicio de producción autenticado.

Este es el complemento ejecutable del [Laboratorio 4](../../README.md). El servidor expone
dos herramientas, pero el operador debe autorizar explícitamente sus efectos secundarios.
Una lista de permitidos es el conjunto de URL de repositorios que el operador permite.

## Instalar y ejecutar

Desde este directorio en PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

El endpoint es `http://127.0.0.1:3001/mcp`. Para clientes stdio, usa el mismo
intérprete con `src\__init__.py stdio`. Ambas herramientas aparecen de inmediato,
pero se rechazan los efectos secundarios hasta que el operador configure los permisos.
Detén el servidor HTTP con Ctrl+C cuando hayas terminado.

Para uv, establece `UV_PROJECT_ENVIRONMENT` en una ruta específica corta, como
`$env:TEMP\mcp10-github-uv`. Para la resolución transitiva confirmada, ejecuta
`uv sync --frozen --extra dev
--python 3.13.17` y luego `uv run --frozen python src/__init__.py http`.
Consulta las [notas de configuración y plataforma del módulo](../../../README.md#install-and-test-the-complete-module).

## Autorizar un flujo de trabajo específico

Detén el listener antes de cambiar su entorno. En tu propia terminal,
selecciona un espacio de trabajo existente dedicado que no sea la copia de trabajo del currículo.
Usa un repositorio de GitHub HTTPS que tengas autorización para leer:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Crea `C:\mcp-workshop` tú mismo primero; el servidor no elegirá un espacio de trabajo
por ti. En macOS/Linux, usa una ruta absoluta nativa al ejecutable de VS Code, no
un contenedor de shell. Insiders usa `MCP_VSCODE_INSIDERS_EXE` y el argumento
de herramienta `use_insiders: true`.

| Herramienta | Argumentos | Resultado estructurado satisfactorio |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Carpeta y URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Carpeta y editor |

Para clonar, usa una URL incluida exactamente en la lista de permitidos y una nueva carpeta de destino relativa.
El inicio del editor toma una carpeta relativa existente y un `use_insiders` opcional.
Se pueden separar varias URL de repositorios aprobadas con comas. No se aceptan comodines,
credenciales en URL, URL de Git locales ni hosts arbitrarios.
Los submódulos no se clonan recursivamente. Los argumentos de carpeta deben resolverse estrictamente
dentro del espacio de trabajo. No concedas acceso de escritura a ese espacio de trabajo a
usuarios locales no confiables: las comprobaciones de rutas no son un entorno aislado frente a cambios simultáneos del sistema de archivos.

Primero prueba la detección y el comportamiento de rechazo con las
[instrucciones compartidas de Inspector](../../../inspector/README.md). Un clon real
requiere la aprobación del operador y acceso a la red. Que el resultado de una herramienta confirme el
inicio del editor no demuestra que su interfaz gráfica se haya mostrado ni que el proyecto sea confiable.
Revisa el código clonado y usa la Confianza del espacio de trabajo de VS Code antes de habilitar extensiones,
tareas o scripts del proyecto.

## Depurar y probar

Detén el listener e inícialo bajo debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

En VS Code, selecciona el entorno y conecta Python Debugger al puerto 5678.
Conecta el cliente MCP por separado; no existe un perfil de inicio automático de Toolkit.

Para probar las herramientas sin acciones externas de GitHub o del escritorio, usa el
[entorno de validación en la raíz del módulo](../../../README.md#install-and-test-the-complete-module).
Desde el directorio del módulo:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Las pruebas usan un repositorio Git temporal, un proceso de editor capturado y el envío
real de herramientas MCP. No clonan desde GitHub, modifican la copia de trabajo del currículo
ni inician un editor real.

## Límites de implementación

HTTP se enlaza a loopback con una lista exacta de permitidos para Host/Origin. Establece `PORT` para cambiar
esto y actualiza todas las URL de cliente. No publiques el listener sin autenticación.
Prefiere stdio para aplicaciones de escritorio. El uso en producción requiere los
[controles de autorización y aislamiento](../../../README.md#connect-and-deploy-safely)
descritos en la descripción general del módulo.

## Solución de problemas

- Si se rechaza la clonación, comprueba que la URL coincida exactamente con una entrada en
  `MCP_ALLOWED_REPOSITORIES` y que exista `MCP_WORKSPACE`. Reinicia el
  servidor después de cambiar las variables de entorno.
- Si el destino ya existe, elige otra carpeta relativa. Después de un
  tiempo de espera agotado, inspecciona cualquier destino parcial antes de volver a intentarlo.
- Si se rechaza el inicio del editor, confirma tu aprobación, `MCP_ALLOW_EDITOR`,
  la ruta del ejecutable nativo y que la carpeta exista. Un intento de inicio
  no demuestra que se haya abierto una ventana del editor.
- Si el puerto 3001 está ocupado, detén el otro listener o establece `PORT` y actualiza la
  URL del cliente.

Vuelve al [Laboratorio 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->