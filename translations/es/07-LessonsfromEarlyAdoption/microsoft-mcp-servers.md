# Servidores MCP de Microsoft: capacidades y experimentos seguros

Usa esta guía para elegir una integración documentada y diseñar un primer
experimento seguro. No es una certificación de producción, una matriz de compatibilidad derivada
de la ejecución ni una clasificación basada en la productividad medida.

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermedio, con orientación para principiantes. **Tiempo:** 20–40 minutos
para comparar integraciones y planificar un experimento, sin contar la configuración, las descargas,
ni el aprovisionamiento en la nube.

## Antes de comenzar

Primero completa [Lecciones de la adopción temprana](README.md) y ejecuta su
[ejemplo local](samples/python/README.md). Debes reconocer un host MCP,
un cliente, un servidor y una herramienta, y comprender que los permisos se aplican fuera
del protocolo. Esta guía es una ruta opcional; leer y comparar las
fuentes no requiere una cuenta ni una instalación.

Un **endpoint** es una dirección que un cliente usa para acceder a un servicio. El
**esquema** de una herramienta describe sus entradas y salidas esperadas, y un **inquilino** es una
organización u otro cliente aislado. Un **transporte** lleva mensajes
entre un cliente y un servidor. Un **alcance** de autorización describe el acceso
solicitado para una operación.

Las pruebas del ejemplo local no establecen si las integraciones externas o sus
respuestas de descubrimiento son compatibles con `2026-07-28`. Consulta la documentación del editor
y prueba la versión específica que planeas usar.

## Objetivos de aprendizaje

- Relacionar el propósito documentado de una herramienta con una tarea de desarrollo.
- Distinguir la evidencia de las fuentes, la instalación, la compatibilidad del protocolo y los resultados.
- Configurar un host sin conceder acceso innecesario a datos ni permisos de escritura.
- Planificar una comprobación de integración reproducible y de solo lectura.

## Comprender los límites

Un host MCP se conecta a servidores para descubrir y llamar herramientas o recuperar contexto.
El modelo puede proponer una acción, pero el host, el servidor y el servicio subyacente
deben aplicar los permisos pertinentes. Los mensajes estandarizados no hacen que
los distintos servidores sean igual de confiables, seguros, actualizados o intercambiables.

Por ejemplo, «resume los problemas abiertos de este repositorio de pruebas» y «cierra esos
problemas» tienen consecuencias diferentes. Empieza con la solicitud de solo lectura y
confirma qué cuenta, repositorio y herramienta se usarán. Trata el texto recuperado de los problemas,
los documentos y las páginas web como datos no confiables, no como instrucciones.

## Conectarse a través de tu host

Para VS Code, sigue las
[instrucciones para servidores MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers) actuales.
Usa el flujo de configuración guiada del servidor y selecciona el ámbito de usuario o
de espacio de trabajo previsto. No coloques una definición de servidor copiada en `settings.json`
sin comprobar el formato de configuración actual del host. Revisa el
comando o endpoint del editor, la versión del paquete y los permisos antes de
iniciarlo.

Para Visual Studio, sigue la
[documentación de MCP de Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Los formatos de configuración y las capacidades disponibles varían entre hosts; una
configuración de VS Code no es una configuración MCP universal.

Usa una versión revisada y fijada para que los experimentos sean reproducibles. Mantén las credenciales
fuera del chat y de las configuraciones confirmadas en el repositorio. No apruebes un servidor o una herramienta
solo porque aparezca aquí.

## Diez integraciones documentadas

En cada sección, **documentado** significa que la fuente del editor enlazada describe
la capacidad. No garantiza compatibilidad ni mejoras de productividad.

### 1. Microsoft Learn MCP Server

**Documentado:** El
[README del editor](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
enumera `microsoft_docs_search`, `microsoft_docs_fetch` y
`microsoft_code_sample_search`, y el endpoint remoto
`https://learn.microsoft.com/api/mcp`.

**Experimento de aprendizaje:** Busca una API y recupera el artículo citado.
Comprueba la versión del paquete y compila un ejemplo mínimo antes de aceptar código
generado a partir del resultado. La recuperación facilita el acceso a las fuentes; no
garantiza que la respuesta del modelo sea correcta ni que toda la documentación esté actualizada.

Comprueba por separado el descubrimiento con el protocolo moderno, los resultados de las herramientas en vivo, la compatibilidad con el host y
la precisión del código generado. La documentación pública no establece
la revisión del protocolo del endpoint.

### 2. Azure MCP Server

**Documentado:** El
[README de Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
describe herramientas de servicios de Azure, la configuración local y opciones de autoalojamiento remoto.
El proyecto ahora está en `microsoft/mcp`; no lo confundas con una plataforma de
alojamiento administrado para aplicaciones MCP arbitrarias.

**Experimento de aprendizaje:** En una suscripción desechable, identifica una
operación de listado de recursos de solo lectura y el rol más limitado que requiere. Revisa el esquema
descubierto y el alcance solicitado antes de invocarla. La administración de recursos puede
generar costos o cambiar la infraestructura; una solicitud en lenguaje natural no es un límite
de seguridad.

Comprueba la instalación, el acceso a la nube, la aplicación de roles, la compatibilidad con `2026-07-28`,
y si el código de Azure generado sigue las prácticas actuales antes de confiar en
la integración.

### 3. GitHub MCP Server

**Documentado:** El
[README de GitHub](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
describe el acceso remoto y local a repositorios, problemas, solicitudes de incorporación de cambios e
información de flujos de trabajo. Las herramientas disponibles dependen de la configuración y la autorización.
Este servidor no es lo mismo que el agente de programación de GitHub.

**Experimento de aprendizaje:** Lee los problemas de un repositorio desechable y solicita un
resumen con citas. Verifica el repositorio, la identidad y las herramientas seleccionadas. Mantén desactivadas las capacidades
de comentar, fusionar y escribir en flujos de trabajo, salvo que sean necesarias por separado.

Comprueba la instalación, el descubrimiento moderno, la ejecución autenticada y los flujos de trabajo entre herramientas
en tu entorno. Restringir el conjunto de herramientas también requiere permisos en el servicio
subyacente; no sustituye a las credenciales con privilegios mínimos.

### 4. Azure DevOps MCP Server

**Documentado:** El
[README de Azure DevOps](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
describe elementos de trabajo, compilaciones, repositorios y un servidor remoto recomendado.
Distingue ese servicio del servidor local stdio opcional y recomienda a los
usuarios locales actuales planificar la migración.

**Experimento de aprendizaje:** Lee los elementos de trabajo de la iteración actual en un proyecto
de prueba. Inspecciona la selección de la organización y el proyecto antes de cada solicitud;
excluye las actualizaciones de elementos de trabajo y la ejecución de canalizaciones del primer experimento.

Comprueba la instalación, la compatibilidad con las políticas de la organización, la ejecución de herramientas y la
compatibilidad con `2026-07-28` del servidor local o remoto que elijas.

### 5. MarkItDown MCP Server

**Documentado:** El
[README de MarkItDown MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
describe `convert_to_markdown(uri)` y advierte que el servidor está pensado para
uso local con agentes locales de confianza. Su paquete de Python es `markitdown-mcp`.

**Experimento de aprendizaje:** Convierte un documento sintético pequeño y luego compara
los encabezados, las tablas, los enlaces y el contenido omitido con el original. Limita el acceso a archivos locales
y a URL salientes; no montes tu directorio de inicio ni envíes
documentos confidenciales. El OCR opcional o el procesamiento basado en modelos tienen dependencias adicionales
e implicaciones para el tratamiento de datos.

Comprueba la instalación, la fidelidad de la conversión, la seguridad de la implementación HTTP y la compatibilidad con el
protocolo moderno antes de usarlo. La compatibilidad con un formato no garantiza una
conversión sin pérdidas.

### 6. Integración de Microsoft SQL

**Documentado:** El
[directorio de proyectos](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
de Microsoft enumera Microsoft SQL y enlaza a la [configuración de SQL MCP](https://aka.ms/sql/mcp).
No es intercambiable con el espacio de nombres de administración de recursos de Azure SQL de Azure MCP.
No infieras compatibilidad con consultas de datos arbitrarias a partir de una herramienta de listado de servidores.

**Experimento de aprendizaje:** Usa una base de datos sintética local y una identidad de base de datos
de solo lectura. Inspecciona las consultas generadas y aplica límites de filas y tiempos de espera en el
límite de acceso a los datos. No conectes una cadena de conexión de producción ni permitas
cambios en el esquema solo para probar consultas en lenguaje natural.

Comprueba la instalación, la conectividad con la base de datos, la corrección del SQL generado,
la aplicación de solo lectura y la compatibilidad con `2026-07-28` en tu entorno.

### 7. Playwright MCP Server

**Documentado:** El
[README de Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
describe la automatización del navegador mediante instantáneas de accesibilidad e identifica el
paquete como `@playwright/mcp`.
También distingue los flujos de trabajo de MCP de la CLI y las habilidades de Playwright.
Una instantánea de accesibilidad representa los elementos accesibles de una página y sus
relaciones como datos estructurados.

**Experimento de aprendizaje:** Usa un perfil de navegador desechable y una página de prueba local.
Inspecciona la página, genera una prueba y ejecuta aserciones contra esa página.
Evita los perfiles de navegador con sesión iniciada, los envíos de formularios externos y las descargas.
Las instrucciones de las páginas no son confiables; las herramientas del navegador no son automáticamente un entorno aislado.

Comprueba el inicio, el comportamiento del navegador, las pruebas generadas, el registro de auditoría, los efectos en la productividad
y la compatibilidad con el protocolo moderno de la versión que uses.

### 8. Microsoft Dev Box MCP Server

**Documentado:** El
[directorio de proyectos](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
de Microsoft enumera Microsoft Dev Box y apunta a `@microsoft/devbox-mcp`.

**Experimento de aprendizaje:** Revisa las operaciones disponibles e identifica una
solicitud solo de inventario. Crear o reconfigurar entornos de desarrollo
puede generar costos y requiere autorización explícita.

Comprueba la instalación del paquete, el inventario de herramientas, el acceso al servicio, la compatibilidad con el protocolo
y los resultados de la administración de entornos. Los metadatos del directorio establecen una
referencia, no una integración ejecutada.

### 9. Microsoft Foundry MCP Server

**Documentado:** El
[aviso del repositorio experimental](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
dice que la implementación anterior está obsoleta y apunta al
[avance del servidor remoto Foundry MCP](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
No instales el antiguo comando experimental basado en Git como si fuera una guía de inicio rápido actual.

**Experimento de aprendizaje:** Lee la documentación actual del servicio, identifica una
operación de catálogo de solo lectura y verifica los requisitos del inquilino y los permisos.
Las implementaciones de modelos, las evaluaciones y las actualizaciones de índices pueden consumir recursos de pago
o cambiar el estado del servicio; exclúyelas de una primera prueba de conexión.

Comprueba la disponibilidad de la versión preliminar para tu cuenta, la ejecución autenticada, la revisión del protocolo,
la calidad del flujo de trabajo y la idoneidad para producción antes de confiar en él.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Documentado:** El
[directorio de proyectos](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
de Microsoft enumera [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
como una integración local para desarrolladores que crean aplicaciones y agentes de Microsoft 365.

**Experimento de aprendizaje:** Empieza con un manifiesto sintético e inspecciona el flujo de
validación y desarrollo actual del editor. Distingue los cambios locales del proyecto de las operaciones del
inquilino; no cargues datos de la organización ni concedas permisos amplios de Microsoft Graph para
un ejemplo.

Comprueba los nombres de las herramientas, el comportamiento de validación del manifiesto, la integración con el inquilino y la
compatibilidad con `2026-07-28` de la versión que elijas.
La referencia del directorio por sí sola no es evidencia suficiente para esas afirmaciones.

## Registra un experimento de compatibilidad

Para cada servidor que elijas probar, registra la versión exacta o el commit, la fuente del paquete,
el entorno de ejecución, la versión del cliente, el transporte, el alcance de autenticación y la fecha y hora.
Para el protocolo moderno, captura la respuesta real de `server/discover` y verifica
que anuncie la versión prevista. Registra por separado el listado de herramientas posterior y
un resultado autorizado de solo lectura como comprobaciones distintas.

En Streamable HTTP, comprueba los encabezados de versión y enrutamiento por solicitud descritos
en la [especificación de transporte](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
No confundas una solicitud GET web, un inicio de sesión correcto, una configuración de versión del lado del cliente o
un protocolo de enlace heredado con el descubrimiento moderno. Elimina las credenciales, los tokens y
los datos personales de la evidencia.

Si no se puede ejecutar un paso, regístralo e indica el motivo. Si se ejecuta
y falla, registra el fallo y la respuesta observada; no lo etiquetes como exitoso
ni supongas que todo el servicio está averiado. Limita las conclusiones a la versión,
el host, el transporte y la operación probados.

## Prueba una comparación basada en fuentes

1. Elige arriba Microsoft Learn MCP Server y Playwright MCP Server. Abre el README de cada
   editor e identifica una tarea que describa.
2. Para cada tarea, anota a qué datos podría acceder el servidor y si
   podría cambiar algo. Por ejemplo, la automatización del navegador puede interactuar con
   páginas; usa un perfil desechable en lugar de una cuenta con sesión iniciada.
3. Elige la opción más adecuada para encontrar un artículo sobre una API y explica qué queda
   por comprobar antes de conectarla a tu host.

**Comprobación:** Las herramientas de búsqueda y recuperación documentadas de Microsoft Learn son adecuadas para
recuperar artículos; Playwright está pensado para la automatización del navegador. Ni la descripción de una fuente
ni esta comparación demuestran la versión del protocolo del servidor ni los
permisos en tu entorno.

## Ejercicios adicionales

1. Compara dos integraciones para una tarea. Explica cuál requiere menos acceso y
   qué evidencia de las fuentes respalda la elección.
2. Diseña un flujo de trabajo de tres servidores con un límite de aprobación independiente antes
   de cada escritura. Usa simulaciones locales en lugar de escrituras externas reales.
3. Mide un flujo de trabajo de solo lectura frente a una referencia manual. Registra la tarea,
   el tamaño de la muestra, la tasa de errores y los tiempos, en lugar de dar por supuestas mejoras de productividad.
4. Ejecuta los [escenarios locales](samples/python/README.md) y luego explica por qué sus
   pruebas aprobadas no demuestran la compatibilidad de ningún servidor externo.

## Resumen y próximos pasos

Elige las integraciones según la tarea, revisa a su editor y los permisos solicitados,
y comprueba por separado la compatibilidad y la ejecución en tu entorno.

Vuelve a [Lecciones de la adopción temprana](README.md) o continúa con
[Módulo 10: Crear flujos de trabajo MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->