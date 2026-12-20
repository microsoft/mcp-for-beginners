# AGENTS.md

## Descripción general del proyecto

**MCP for Beginners** es un currículo educativo de código abierto para aprender el Model Context Protocol (MCP) : un marco estandarizado para las interacciones entre modelos de IA y aplicaciones cliente. Este repositorio ofrece materiales didácticos completos con ejemplos prácticos de código en varios lenguajes de programación.

### Tecnologías clave

- **Lenguajes de programación**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Marcos y SDK**: 
  - Modular MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, anteriormente FastMCP) para Python
  - LangChain4j (Java)
- **Bases de datos**: PostgreSQL con la extensión pgvector
- **Plataformas en la nube**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Herramientas de compilación**: npm, Maven, pip, Cargo
- **Documentación**: Markdown con traducción automatizada a varios idiomas (más de 48 idiomas)

### Arquitectura

- **13 módulos del currículo (00-12)**: Ruta de aprendizaje secuencial, desde los fundamentos hasta temas avanzados
- **Prácticas guiadas**: Ejercicios prácticos con código de solución completo en varios lenguajes
- **Proyectos de ejemplo**: Implementaciones funcionales de servidores y clientes MCP
- **Sistema de traducción**: Flujo de trabajo automatizado de GitHub Actions para admitir varios idiomas
- **Recursos de imagen**: Directorio centralizado de imágenes con versiones traducidas

## Versiones actuales de MCP

Consultado el **2026-12-04 (UTC)** según las fuentes oficiales que aparecen a continuación. Estos son
objetivos de migración, no una afirmación de que todos los ejemplos ya se hayan migrado.
La página de inicio de la especificación y el historial completo de versiones publicadas
identifican ambas **2026-07-28** como la revisión estable más reciente. No se debe usar como objetivo una
versión preliminar ni candidata a versión.

| Componente | Versión objetivo | Compatibilidad con el protocolo o política de ejecución | Fuente oficial |
|---|---|---|---|
| Especificación MCP | `2026-07-28` | Revisión estable actual | [Especificación](https://modelcontextprotocol.io/specification/2026-07-28), [versiones](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [registro de cambios](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| SDK de Python (`mcp`) | `2.3.0` | Usa la versión actual de la `MCPServer` API y verifica el protocolo objetivo | [Versión](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| SDK de TypeScript/JavaScript | `2.4.0` | Usa los paquetes modulares de cliente, servidor y núcleo; no uses el adaptador heredado en los nuevos ejemplos | [Versión](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| Adaptador de Node para TypeScript/JavaScript | `2.1.2` | Las versiones del adaptador tienen su propia secuencia | [Versiones de los paquetes del SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| SDK de# C (`ModelContextProtocol`) | `2.4.1` | Verifica la detección moderna y la negociación por solicitud, no solo la versión del paquete; 2.4.1 (2026-12-04) corrige la serialización de contenido anotado, escribe las propiedades definidas por el usuario con valor null y corrige la doble codificación base64 en el muestreo; la extensión Tasks es un paquete independiente `ModelContextProtocol.Extensions.Tasks` 2.4.1 (dependencia con versión exacta) | [Versión](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| SDK de Java | `2.2.0` | Usa `io.modelcontextprotocol.modern`; la API heredada no es el objetivo | [Versión](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Selecciona `MODERN` explícitamente; un valor predeterminado heredado no demuestra conformidad | [Versión](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| SDK de Rust (`rmcp`) | `3.12.1` | Verifica el comportamiento del protocolo objetivo después de migrar la API | [Versión](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| SDK de Go, si se necesita Go como reemplazo | `1.9.0` | Admite la revisión objetivo; no añadas otro lenguaje sin una razón específica para la lección | [Versión](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Usa esta versión estable, no el valor predeterminado de un espejo de paquetes antiguo | [Versión](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Suite de conformidad upstream | `0.2.0-alpha.12` (confirmación `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Fijada en [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); los fallos esperados están registrados como línea base en [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Una versión preliminar fijada: la etiqueta npm `latest` etiqueta (`0.1.16`) es anterior a `2026-07-28` y no tiene un conjunto de requisitos para ella. Vuelve a fijarla en una versión estable cuando haya una que la cubra `2026-07-28` | [Repositorio de conformidad](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Se comprobó la última versión LTS; usa el mismo objetivo en las instrucciones de los ejemplos y en CI | [Índice de versiones](https://nodejs.org/dist/index.json) |
| SDK de .NET / entorno de ejecución | `10.0.404` / `10.0.15` | Canal LTS activo actual; establece como objetivo `net10.0` | [Metadatos de la versión](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | La familia LTS más reciente de Java es la 25 | [Familias LTS](https://api.adoptium.net/v3/info/available_releases), [versión](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Versión de CPython admitida, seleccionada para una validación reproducible de los ejemplos; no se afirma que 3.13 sea la versión secundaria más reciente | [Versiones de Windows](https://www.python.org/downloads/windows/), [versión](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Se comprobó el compilador estable actual | [Manifiesto del canal estable](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Cada lección actual y el README de cada ejemplo deben indicar:

> Esta lección tiene como objetivo [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa el [registro de cambios de la revisión](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
como lista de comprobación para la migración. No basta con actualizar el SDK: prueba
`server/discover`metadatos de solicitud, `resultType`errores de versión y cada
función que exponga el ejemplo. Actualiza o sustituye los ejemplos en lugar de presentar como actuales comportamientos del protocolo
heredados. Mantén visibles los impedimentos inevitables y
marca como no comprobadas las verificaciones sin ejecutar **NO VERIFICADO** e indica el motivo.

Una llamada satisfactoria en MCP Inspector, una restauración de paquetes correcta y una
prueba satisfactoria de conformidad upstream responden a tres preguntas diferentes: «¿responde este
interlocutor a esta llamada?», «¿se resuelven estos paquetes?» y «¿cumple esta
implementación las comprobaciones de este escenario?». No presentes una como evidencia
de otra.

**Historial de auditorías:** Las auditorías anteriores fechadas y los análisis de brechas se conservan en el historial
para permitir su trazabilidad. Si una auditoría más reciente o esta tabla contradice una anterior, la fuente fechada más reciente la sustituye. Indícalo explícitamente al actualizar una
página que cite una auditoría anterior, en lugar de eliminar el registro previo.
Indícalo explícitamente al actualizar una página que cite una auditoría anterior, en lugar de eliminar el registro previo.

## Comandos de configuración

Este repositorio se centra en la documentación. La mayor parte de la configuración se realiza dentro de proyectos de ejemplo y prácticas individuales.

### Configuración del repositorio

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Trabajo con proyectos de ejemplo

Los proyectos de ejemplo se encuentran en:
- `03-GettingStarted/samples/` Ejemplos específicos de cada lenguaje
- `03-GettingStarted/01-first-server/solution/` Primeras implementaciones de servidor
- `03-GettingStarted/02-client/solution/` Implementaciones de cliente
- `11-MCPServerHandsOnLabs/` Prácticas completas de integración con bases de datos

Cada proyecto de ejemplo contiene sus propias instrucciones de configuración:

#### TypeScript/Proyectos JavaScript
```bash
cd <project-directory>
npm install
npm start
```

#### Proyectos Python
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Proyectos Java
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Flujo de trabajo de desarrollo

### Preparación para MCP 7-28

#### Lista de comprobación de preparación del repositorio

- [x] **Claridad para nuevos colaboradores**: Este archivo define el propósito del repositorio, su
  estructura, las reglas de contribución y las rutas de configuración de los ejemplos.
- [x] **Comandos de compilación/prueba/y lint con indicadores exactos**:
  - Lint de la documentación del repositorio:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Auditoría del patrón de enlaces de la documentación del repositorio:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Validación de ejemplos de TypeScript:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Validación de ejemplos de Python:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Validación de ejemplos de Java:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Un flujo de trabajo realista que pueda convertirse en una herramienta MCP**:
  `validate_curriculum_change`
- [x] **Las entradas y/salidas están especificadas claramente** (consulta la especificación a continuación).
- [x] **Los permisos y los modos de fallo están documentados** (consulta la especificación a continuación).
- [x] **La capacidad de prueba en CI está especificada claramente** (comandos deterministas,
  códigos de salida explícitos y salidas legibles por máquina).

#### Flujo de trabajo candidato para una herramienta MCP: `validate_curriculum_change`

##### Objetivo

Validar los cambios en la documentación del currículo y el estado de salud del código de ejemplo representativo
antes de la fusión.

##### Entradas

- `changed_paths: string[]` (obligatorio) - rutas relativas modificadas en la PR.
- `run_docs_lint: boolean` (predeterminado `true`)
- `run_links_audit: boolean` (predeterminado `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (todo de forma predeterminada `false`)

##### Salidas

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Permisos

- Leer archivos del espacio de trabajo y escribir artefactos generados por la herramienta (por ejemplo, informes de lint
  registros de pruebas) únicamente; no escribir en `translations/` ni en
  `translated_images/`.
- Ejecutar comandos locales de shell.
- Acceso opcional a la red solo para restaurar paquetes (`npm ci`,
  `python -m pip install`, `mvn` resolución de dependencias).
- Sin permiso para enviar cambios, fusionar ni modificar `translations/` ni
  `translated_images/`.

##### Modos de fallo

- `E_NO_INPUT_PATHS`: `changed_paths` vacío.
- `E_INVALID_PATH`: la ruta de entrada sale de la raíz del repositorio.
- `E_LINT_FAILED`: el lint de Markdown termina con un código distinto de cero.
- `E_LINK_AUDIT_FAILED`: el comando de auditoría de enlaces termina con un código distinto de cero.
- `E_SAMPLE_TEST_FAILED`: la prueba o compilación del ejemplo/termina con un código distinto de cero.
- `E_TIMEOUT`: el comando supera el tiempo de espera configurado.

##### Contrato recomendado para CI

Para automatizar la validación, configura un trabajo de CI que:

- Se active con las solicitudes de incorporación de cambios que afecten a `*.md`, al código de ejemplo o a este archivo.
- Ejecute los comandos exactos indicados anteriormente.
- Conserve los registros como artefactos.
- Falle si cualquier código de salida es distinto de cero.

#### Si distribuyes un servidor MCP desde este repositorio

- [ ] Lee el registro de cambios final de MCP `2026-07-28` de la
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Verifica que la versión del SDK seleccionada sea compatible con MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Elimina las suposiciones sobre sesiones y acuerdos iniciales; trata cada solicitud como
  independiente:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Envía los encabezados `Mcp-Method` y `Mcp-Name` para las solicitudes HTTP sin procesar:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Devuelve Invalid Params (`-32602`) si falta un recurso.
- [ ] Migra Roots, Sampling, Logging y Dynamic Client Registration, que están obsoletos
  :
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Usa la extensión Tasks en lugar de la antigua API experimental del núcleo:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Revisa la autorización para reforzar OAuth y OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Estructura de la documentación

- **Módulos 00-12**: Contenido central del currículo en orden secuencial (el módulo 12 está `12-tooling`)
- **traducciones/**: Versiones específicas de cada idioma (generadas automáticamente; no las edites directamente)
- **translated_images/**: Versiones localizadas de las imágenes (generadas automáticamente)
- **imágenes/**: Imágenes y diagramas de origen

### Cómo modificar la documentación

1. Edita únicamente los archivos Markdown en inglés de los directorios de módulos de la raíz (00-12)
2. Actualiza las imágenes del directorio `images/` si es necesario
3. La acción de GitHub co-op-translator generará automáticamente las traducciones
4. Las traducciones se regeneran al enviar cambios a la rama main

### Trabajo con las traducciones

- **Traducción automatizada**: El flujo de trabajo de GitHub Actions gestiona todas las traducciones
- **NO edites manualmente los** archivos del directorio `translations/` «»
- Los metadatos de traducción están integrados en cada archivo traducido
- Idiomas admitidos: más de 48, incluidos árabe, chino, francés, alemán, hindi, japonés, coreano, portugués, ruso, español y muchos más

## Instrucciones de pruebas

### Validación de la documentación

Como se trata principalmente de un repositorio de documentación, las pruebas se centran en:

1. **Auditoría del patrón de enlaces**: Enumera los enlaces Markdown para revisarlos

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Validación de ejemplos de código**: Comprueba que los ejemplos de código se compilen/y ejecuta

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Lint de Markdown**: Comprueba la coherencia del formato

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Pruebas de proyectos de ejemplo

Cada ejemplo específico de un lenguaje incluye su propio enfoque de pruebas:

#### TypeScript/JavaScript
```bash
npm test
npm run build
```

#### Python
```bash
pytest
python -m pytest tests/
```

#### Java
```bash
mvn test
mvn verify
```

## Directrices de estilo del código

### Estilo de la documentación

- Usa un lenguaje claro y accesible para principiantes
- Incluye ejemplos de código en varios lenguajes cuando corresponda
- Sigue las prácticas recomendadas de Markdown:
  - Usa encabezados al estilo ATX (`#` sintaxis)
  - Usa bloques de código delimitados con identificadores de lenguaje
  - Incluye texto alternativo descriptivo para las imágenes
  - Procura que las líneas tengan una longitud razonable (No hay un límite estricto, pero usa el sentido común)

### Estilo de los ejemplos de código

#### TypeScript/JavaScript
- Usa módulos ES (`import`/`export`)
- Sigue las convenciones del modo estricto de TypeScript
- Incluye anotaciones de tipos
- Usa como destino ES2022

#### Python
- Sigue las directrices de estilo PEP 8
- Usa sugerencias de tipos cuando corresponda
- Incluye docstrings para funciones y clases
- Usa las funciones modernas de Python (3.10 o posterior, la versión mínima compatible con el `mcp` SDK)

#### Java
- Sigue las convenciones de Spring Boot
- Usa las funciones de Java 21
- Sigue la estructura estándar de proyectos Maven
- Incluye comentarios Javadoc

### Organización de archivos

```
<module-number>-<ModuleName>/
├── README.md              # Main module content
├── samples/               # Code examples (if applicable)
│   ├── typescript/
│   ├── python/
│   ├── java/
│   └── ...
└── solution/              # Complete working solutions
    └── <language>/
```

## Compilación e implementación

### Implementación de la documentación

El repositorio usa GitHub Pages o un servicio similar para alojar la documentación (si corresponde). Los cambios en la rama principal activan:

1. Flujo de trabajo de traducción (`.github/workflows/co-op-translator.yml`)
2. Traducción automatizada de todos los archivos Markdown en inglés
3. Localización de imágenes según sea necesario

### No se requiere ningún proceso de compilación

Este repositorio contiene principalmente documentación en Markdown. No se necesita compilar ni realizar ningún otro paso de compilación para el contenido básico del plan de estudios.

### Implementación de proyectos de ejemplo

Los proyectos de ejemplo individuales pueden incluir instrucciones de implementación:
- Consulta `03-GettingStarted/09-deployment/` para obtener instrucciones sobre la implementación de servidores MCP
- ejemplos de implementación de Azure Container Apps en `11-MCPServerHandsOnLabs/`

## Directrices para contribuir

### Proceso de solicitud de incorporación de cambios

1. **Bifurca y clona**: Bifurca el repositorio y clona tu bifurcación localmente
2. **Crea una rama**: Usa nombres de rama descriptivos (por ejemplo, `fix/typo-module-3`, `add/python-example`)
3. **Realiza los cambios**: Edita solo los archivos Markdown en inglés (no las traducciones)
4. **Prueba localmente**: Verifica que Markdown se muestre correctamente
5. **Envía una solicitud de incorporación de cambios**: Usa títulos y descripciones claros para la solicitud de incorporación de cambios
6. **CLA**: Firma el Acuerdo de licencia de colaborador de Microsoft cuando se te solicite

### Formato del título de la solicitud de incorporación de cambios

Usa títulos claros y descriptivos:
- `[Module XX] Brief description` para cambios específicos de un módulo
- `[Samples] Description` para cambios en el código de ejemplo
- `[Docs] Description` para actualizaciones generales de la documentación

### Qué aportar

- Correcciones de errores en la documentación o en los ejemplos de código
- Nuevos ejemplos de código en otros lenguajes
- Aclaraciones y mejoras del contenido existente
- Nuevos estudios de caso o ejemplos prácticos
- Informes de problemas sobre contenido poco claro o incorrecto

### Qué NO hacer

- No edites directamente los archivos del directorio `translations/` directorio
- No edites el directorio `translated_images/` directorio
- No agregues archivos binarios grandes sin consultarlo
- No cambies los archivos del flujo de trabajo de traducción sin coordinarlo

## Notas adicionales

### Mantenimiento del repositorio

- **Registro de cambios**: Todos los cambios importantes se documentan en `changelog.md`
- **Guía de estudio**: Usa `study_guide.md` para obtener una descripción general de la navegación del plan de estudios
- **Plantillas de problemas**: Usa las plantillas de problemas de GitHub para informar errores y solicitar funciones
- **Código de conducta**: Todos los colaboradores deben cumplir el Código de conducta de código abierto de Microsoft

### Ruta de aprendizaje

Sigue los módulos en orden secuencial (00-12) para lograr un aprendizaje óptimo:
1. **00-02**: Fundamentos (Introducción, conceptos básicos y seguridad)
2. **03**: Introducción con implementación práctica
3. **04-05**: Implementación práctica y temas avanzados
4. **06-10**: Comunidad, prácticas recomendadas y aplicaciones del mundo real
5. **11**: Laboratorios completos de integración de bases de datos (13 laboratorios secuenciales)
6. **12**: Herramientas para el desarrollo de MCP

### Recursos de soporte

- **Documentación**: https://modelcontextprotocol.io/
- **Especificación**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Comunidad y debate**: [Discord de Microsoft Foundry](https://aka.ms/foundry/discord)
- **Cursos relacionados**: Consulta README.md para ver otras rutas de aprendizaje de Microsoft

### Solución de problemas comunes

**P: Mi solicitud de incorporación de cambios no supera la comprobación de traducción**
R: Asegúrate de haber editado solo archivos Markdown en inglés en los directorios raíz de los módulos, no las versiones traducidas.

**P: ¿Cómo agrego un nuevo idioma??**
R: La compatibilidad con idiomas se administra mediante el flujo de trabajo co-op-translator. Abre un problema para hablar sobre la incorporación de nuevos idiomas.

**P: Los ejemplos de código no funcionan**
R: Asegúrate de haber seguido las instrucciones de configuración del archivo README del ejemplo específico. Comprueba que tengas instaladas las versiones correctas de las dependencias.

**P: Las imágenes no se muestran**
R: Comprueba que las rutas de las imágenes sean relativas y usen barras diagonales. Las imágenes deben estar en el directorio `images/` o en `translated_images/` para las versiones localizadas.

### Consideraciones de rendimiento

- El flujo de trabajo de traducción puede tardar varios minutos en completarse
- Las imágenes grandes deben optimizarse antes de confirmarlas
- Procura que los archivos Markdown individuales tengan un tema concreto y un tamaño razonable
- Usa enlaces relativos para facilitar la portabilidad

### Gobernanza del proyecto

Este proyecto sigue las prácticas de código abierto de Microsoft:
- Licencia MIT para el código y la documentación
- Código de conducta de código abierto de Microsoft
- Se requiere un CLA para contribuir
- Problemas de seguridad: sigue las directrices de SECURITY.md
- Soporte: consulta SUPPORT.md para obtener recursos de ayuda

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->