# Laboratorio 4: Automatizar un flujo de trabajo de GitHub y VS Code

Cree herramientas MCP que clonen un repositorio de GitHub explícitamente autorizado y abran
la carpeta resultante en VS Code con MCP SDK **2.3.0**.
Esta lección apunta a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nivel:** Intermedio. **Tiempo:** 45–90 minutos, sin contar configuración, descargas,
y aprovisionamiento en la nube.

## Objetivos de aprendizaje

- Separar la intención del modelo de la autorización del operador.
- Restringir el acceso al sistema de archivos y a los procesos antes de añadir herramientas a un agente.
- Devolver resultados tipados y errores de ejecución explícitos.
- Probar herramientas con efectos secundarios a través de rutas MCP reales con entornos de prueba aislados.
- Distinguir el código didáctico local de un servicio de producción autenticado.

## Requisitos previos

Completa [Laboratorios 1-3](../README.md#learning-path). Instala CPython **3.13.17**
y Git. El inicio del editor propiamente dicho también requiere VS Code o VS Code
Insiders y aprobación explícita del operador. La depuración usa debugpy opcional
**1.8.22** y [Inspector **2.18.0**](../inspector/README.md).
No se requiere una suscripción a un modelo para las pruebas.

## Diseñar las herramientas

Lea [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Proporciona
 `git_clone_repo` and `open_in_vscode`; la herramienta meteorológica copiada ha sido eliminada.
Las herramientas devuelven modelos Pydantic para que los clientes reciban salida legible por máquina.

El operador (la persona que ejecuta el servidor) configura un
 `MCP_WORKSPACE`. Una allowlist es un conjunto explícito de valores permitidos.
Cada carpeta solicitada debe resolverse estrictamente dentro de ella. La clonación además
requiere una URL HTTPS exacta de GitHub en `MCP_ALLOWED_REPOSITORIES`.
Se rechazan los objetivos existentes. El proceso Git no recorre submódulos
y tiene un tiempo de espera limitado. No se usa shell.

Abrir un proyecto es un efecto secundario separado. Requiere `MCP_ALLOW_EDITOR=1`
y un ejecutable nativo de confianza en `MCP_VSCODE_EXE` o
`MCP_VSCODE_INSIDERS_EXE`. Las herramientas no convierten una ruta suministrada por el modelo en
un comando de shell ni dependen de las asociaciones de archivos de Windows.

Una anotación como `destructiveHint: false` es metadatos descriptivos, no
una concesión de autorización. Un despliegue autenticado aún necesita permisos por usuario
y un flujo de confirmación antes de clonar o lanzar un editor.

## Ejecutar el ejemplo

Siga la [configuración y comandos exactos del ejemplo](code/github_mcp_server/README.md).
Por defecto, el descubrimiento funciona pero ambas herramientas rechazan los efectos secundarios. Mantenga esa
configuración por defecto mientras explora esquemas y resultados de error en Inspector.
Pruebe `git_clone_repo` con una URL HTTPS de GitHub y una nueva carpeta relativa
sin configurar una allowlist. Espere un error que diga que el repositorio no está
en `MCP_ALLOWED_REPOSITORIES`; no debería iniciarse ninguna clonación.

Para Agent Builder de escritorio o el modo agente Copilot, agregue manualmente el
endpoint HTTP Streamable local, o configure el proceso stdio. Use solo una versión de host
que soporte el protocolo objetivo y apruebe solo las herramientas previstas.
Elija un modelo disponible en su cuenta; no dependa de un nombre de modelo de
el taller antiguo.

Después de que el operador configure el espacio de trabajo, la allowlist del repositorio y el editor,
un prompt de ejemplo es:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Los prompts de herramienta no reemplazan la confirmación impuesta por el host. No proporcione
credenciales ni ejecute este prompt contra un repositorio real durante la
validación.

## Probar sin mutaciones externas

Desde el [entorno de validación en la raíz del módulo](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

La prueba de Git crea y clona un repositorio local temporal. Reemplaza solo
la fuente remota de GitHub, por lo que el comportamiento real de Git y del sistema de archivos se ejecuta dentro
del fixture. La prueba del editor captura la invocación exacta del proceso nativo
sin abrir una aplicación. Casos de destino repetido, URL inválida, escape de ruta,
de permiso y de tiempo de espera devuelven errores explícitos a través de MCP.

Estas pruebas no son prueba de un clon real de GitHub ni de una GUI de escritorio. Ejecute tales
comprobaciones solo con permiso separado en un directorio dedicado. Vea la
[límite de producción](../README.md#connect-and-deploy-safely) antes de desplegar
cualquier servicio que lance procesos.

## Comprobar y solucionar problemas

¿Por qué el prompt de ejemplo no es suficiente autorización? El modelo puede solicitar
una herramienta, pero el servidor aplica el espacio de trabajo, la allowlist de URL y la configuración del editor;
un host de producción también necesita confirmación específica del usuario. Si una llamada
es rechazada después de la aprobación, verifique la URL exacta, el espacio de trabajo existente y
la carpeta relativa usando las [instrucciones del ejemplo](code/github_mcp_server/README.md#troubleshooting).

## Resultados del taller

Ha practicado la selección de modelos, el descubrimiento moderno de herramientas, la automatización del navegador,
capacidades meteorológicas tipadas y herramientas de flujo de trabajo conscientes de la autorización.
Anterior: [Laboratorio 3: Construir y depurar un servidor meteorológico](../lab3/README.md).
Continúe con
[Módulo 11](../../11-MCPServerHandsOnLabs/README.md), o revise el
[Resumen del Módulo 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->