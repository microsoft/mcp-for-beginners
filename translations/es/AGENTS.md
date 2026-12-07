# AGENTS.md

## Descripción general del proyecto

**MCP para principiantes** es un currículo educativo de código abierto para aprender el Model Context Protocol (MCP), un marco estandarizado para las interacciones entre modelos de IA y aplicaciones cliente. Este repositorio ofrece materiales de aprendizaje integrales con ejemplos prácticos de código en varios lenguajes de programación.

### Tecnologías clave

- **Lenguajes de programación**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Marcos de trabajo y SDK**: 
  - SDK modular de MCP (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, antes FastMCP) para Python
  - LangChain4j (Java)
- **Bases de datos**: PostgreSQL con la extensión pgvector
- **Plataformas en la nube**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Herramientas de compilación**: npm, Maven, pip, Cargo
- **Documentación**: Markdown con traducción automatizada a varios idiomas (más de 48 idiomas)

### Arquitectura

- **13 módulos curriculares (00-12)**: Ruta de aprendizaje secuencial, desde los fundamentos hasta los temas avanzados
- **Laboratorios prácticos**: Ejercicios prácticos con código de solución completo en varios lenguajes
- **Proyectos de ejemplo**: Implementaciones funcionales de servidores y clientes MCP
- **Sistema de traducción**: Flujo de trabajo automatizado de GitHub Actions para admitir varios idiomas
- **Recursos de imagen**: Directorio de imágenes centralizado con versiones traducidas

## Versiones actuales de MCP

Verificado el **2026-12-04 (UTC)** con las fuentes oficiales que se indican a continuación. Estas son
versiones objetivo para la migración, no una afirmación de que todos los ejemplos ya se hayan migrado.
Tanto la página principal de la especificación como el historial completo de versiones publicadas
identifican **2026-07-28** como la última revisión estable. No se debe apuntar a una
versión preliminar ni a una candidata a versión.

| Componente | Versión objetivo | Compatibilidad con el protocolo o política de ejecución | Fuente oficial |
|---|---|---|---|
| Especificación de MCP | `2026-07-28` | Revisión estable actual | [Especificación](https://modelcontextprotocol.io/specification/2026-07-28), [versiones](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [registro de cambios](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| SDK de Python (`mcp`) | `2.3.0` | Usar la API actual de `MCPServer` y verificar el protocolo objetivo | [Versión](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| SDK de TypeScript/JavaScript | `2.4.0` | Usar los paquetes modulares de cliente, servidor y núcleo; no usar el adaptador heredado en ejemplos nuevos | [Versión](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| Adaptador Node de TypeScript/JavaScript | `2.1.2` | Las versiones del adaptador tienen su propia secuencia de versiones | [Versiones de los paquetes del SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| SDK de C# (`ModelContextProtocol`) | `2.4.1` | Verificar la detección moderna y la negociación por solicitud, no solo la versión del paquete; 2.4.1 (2026-12-04) corrige la serialización de contenido anotado, escribe las propiedades definidas por el usuario con valor null y corrige la doble codificación base64 en el muestreo; la extensión Tasks es el paquete `ModelContextProtocol.Extensions.Tasks` 2.4.1 independiente (dependencia de versión exacta) | [Versión](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| SDK de Java | `2.2.0` | Usar `io.modelcontextprotocol.modern`; la API heredada no es el objetivo | [Versión](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Seleccionar `MODERN` explícitamente; un valor predeterminado heredado no demuestra conformidad | [Versión](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| SDK de Rust (`rmcp`) | `3.12.1` | Verificar el comportamiento con el protocolo objetivo después de migrar la API | [Versión](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| SDK de Go, si se necesita Go como reemplazo | `1.9.0` | Admite la revisión objetivo; no agregar otro lenguaje sin una razón específica de la lección | [Versión](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.17.0` | Usar esta versión estable, no un valor predeterminado antiguo de un espejo de paquetes | [Versión](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) |
| Suite de conformidad upstream | `0.2.0-alpha.12` (confirmación `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Fijada en [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); los fallos previstos se establecen como línea base en [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Una versión preliminar fijada: la etiqueta npm `latest` (`0.1.16`) es anterior a `2026-07-28` y no tiene un conjunto de requisitos para ella. Volver a fijar a una versión estable cuando haya una que cubra `2026-07-28` | [Repositorio de conformidad](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Última versión LTS verificada; usar el mismo objetivo en las instrucciones de los ejemplos y en CI | [Índice de versiones](https://nodejs.org/dist/index.json) |
| SDK / entorno de ejecución de .NET | `10.0.404` / `10.0.15` | Canal LTS activo actual; apuntar a `net10.0` | [Metadatos de versión](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | La familia LTS más reciente de Java es la 25 | [Familias LTS](https://api.adoptium.net/v3/info/available_releases), [versión](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Versión de CPython admitida, seleccionada para validar ejemplos de forma reproducible; no se afirma que 3.13 sea la versión menor más reciente | [Versiones de Windows](https://www.python.org/downloads/windows/), [versión](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Compilador estable actual verificado | [Manifiesto del canal estable](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Cada lección actual y cada README de ejemplo debe indicar:

> Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa el [registro de cambios de la revisión](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
como lista de verificación de migración. Actualizar un SDK no es suficiente: prueba
`server/discover`, los metadatos de solicitud, `resultType`, los errores de versión y cada
función que exponga el ejemplo. Actualiza o reemplaza los ejemplos en lugar de presentar
el comportamiento heredado del protocolo como actual. Mantén visibles los impedimentos inevitables y
marca las comprobaciones no ejecutadas como **NO VERIFICADAS**, indicando el motivo.

Una llamada exitosa en MCP Inspector, una restauración correcta de paquetes y un escenario de conformidad
upstream superado responden a tres preguntas distintas: «¿responde este
par a esta llamada?», «¿se resuelven estos paquetes?» y «¿cumple esta
implementación las comprobaciones de este escenario?». No presentes una como evidencia
de otra.

**Historial de auditorías:** Las auditorías y análisis de brechas anteriores, con sus fechas, se conservan en el historial
para garantizar la trazabilidad. Si una auditoría más reciente o esta tabla discrepa de una
anterior, prevalece la fuente con fecha más reciente. Indícalo explícitamente cuando actualices una
página que cite una auditoría anterior, en lugar de eliminar el registro previo.

## Comandos de configuración

Este repositorio se centra en la documentación. La mayor parte de la configuración se realiza en proyectos de ejemplo y laboratorios individuales.

### Configuración del repositorio

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Trabajo con proyectos de ejemplo

Los proyectos de ejemplo se encuentran en:
- `03-GettingStarted/samples/` - Ejemplos específicos de cada lenguaje
- `03-GettingStarted/01-first-server/solution/` - Primeras implementaciones de servidor
- `03-GettingStarted/02-client/solution/` - Implementaciones de cliente
- `11-MCPServerHandsOnLabs/` - Laboratorios integrales de integración con bases de datos

Cada proyecto de ejemplo incluye sus propias instrucciones de configuración:

#### Proyectos de TypeScript/JavaScript
```bash
cd <project-directory>
npm install
npm start
```

#### Proyectos de Python
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Proyectos de Java
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Flujo de trabajo de desarrollo

### Preparación para MCP 7-28

#### Lista de verificación de preparación del repositorio

- [x] **Claridad para nuevos colaboradores**: Este archivo define el propósito del repositorio,
  su estructura, las reglas de contribución y las rutas de configuración de los ejemplos.
- [x] **Comandos de compilación/prueba/lint con indicadores exactos**:
  - Lint de la documentación del repositorio:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Auditoría de patrones de enlaces en la documentación del repositorio:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Validación de ejemplos de TypeScript:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Validación de ejemplos de Python:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Validación de ejemplos de Java:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Un flujo de trabajo realista que pueda convertirse en una herramienta MCP**:
  `validate_curriculum_change`
- [x] **Las entradas y salidas son explícitas** (consulta la especificación a continuación).
- [x] **Los permisos y los modos de fallo están documentados** (consulta la especificación a continuación).
- [x] **La posibilidad de probarlo en CI es explícita** (comandos deterministas, códigos
  de salida explícitos y salidas legibles por máquina).

#### Flujo de trabajo candidato para una herramienta MCP: `validate_curriculum_change`

##### Objetivo

Validar los cambios en la documentación curricular y el estado del código
de ejemplo representativo antes de la integración.

##### Entradas

- `changed_paths: string[]` (obligatorio): rutas relativas modificadas en la solicitud de incorporación de cambios.
- `run_docs_lint: boolean` (predeterminado `true`)
- `run_links_audit: boolean` (predeterminado `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (predeterminado: todos `false`)

##### Salidas

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Permisos

- Leer archivos del espacio de trabajo y escribir únicamente artefactos generados por la herramienta (p. ej., informes de lint,
  registros de pruebas); no escribir en `translations/` ni en
  `translated_images/`.
- Ejecutar comandos locales de shell.
- Acceso opcional a la red solo para restaurar paquetes (resolución de dependencias de `npm ci`,
  `python -m pip install`, `mvn`).
- Sin permiso para enviar cambios, fusionar ni modificar `translations/` o
  `translated_images/`.

##### Modos de fallo

- `E_NO_INPUT_PATHS`: `changed_paths` está vacío.
- `E_INVALID_PATH`: la ruta de entrada escapa de la raíz del repositorio.
- `E_LINT_FAILED`: el lint de Markdown devuelve un código distinto de cero.
- `E_LINK_AUDIT_FAILED`: el comando de auditoría de enlaces devuelve un código distinto de cero.
- `E_SAMPLE_TEST_FAILED`: la prueba o compilación del ejemplo devuelve un código distinto de cero.
- `E_TIMEOUT`: se superó el tiempo de espera configurado para el comando.

##### Contrato recomendado para CI

Para automatizar la validación, configura un trabajo de CI que:

- Se active con solicitudes de incorporación de cambios que afecten a `*.md`, al código de ejemplo o a este archivo.
- Ejecute los comandos exactos indicados arriba.
- Conserve los registros como artefactos.
- Haga fallar el trabajo ante cualquier código de salida distinto de cero.

#### Si publicas un servidor MCP desde este repositorio

- [ ] Lee el registro de cambios final de MCP `2026-07-28`:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Verifica que la versión del SDK seleccionada admita MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Elimina las suposiciones sobre sesiones y negociación inicial; trata cada solicitud como
  independiente:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Envía los encabezados `Mcp-Method` y `Mcp-Name` para solicitudes HTTP sin procesar:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Devuelve Invalid Params (`-32602`) si falta un recurso.
- [ ] Migra Roots, Sampling, Logging y el registro dinámico de clientes, obsoletos:

  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Usa la extensión Tasks en lugar de la antigua API experimental del núcleo:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Revisa la autorización para reforzar OAuth y OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Estructura de la documentación

- **Módulos 00-12**: Contenido curricular principal en orden secuencial (el módulo 12 es `12-tooling`)
- **translations/**: Versiones específicas de cada idioma (generadas automáticamente, no editar directamente)
- **translated_images/**: Versiones localizadas de las imágenes (generadas automáticamente)
- **images/**: Imágenes y diagramas originales

### Cómo hacer cambios en la documentación

1. Edita únicamente los archivos Markdown en inglés de los directorios raíz de los módulos (00-12)
2. Actualiza las imágenes del directorio `images/` si es necesario
3. La acción de GitHub co-op-translator generará automáticamente las traducciones
4. Las traducciones se regeneran al enviar cambios a la rama main

### Trabajo con traducciones

- **Traducción automatizada**: El flujo de trabajo de GitHub Actions gestiona todas las traducciones
- **NO edites manualmente** los archivos del directorio `translations/`
- Los metadatos de traducción están integrados en cada archivo traducido
- Idiomas admitidos: más de 48 idiomas, incluidos árabe, chino, francés, alemán, hindi, japonés, coreano, portugués, ruso, español y muchos más

## Instrucciones de prueba

### Validación de la documentación

Como este es principalmente un repositorio de documentación, las pruebas se centran en:

1. **Auditoría de patrones de enlaces**: Enumerar los enlaces Markdown para revisarlos

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Validación de ejemplos de código**: Comprobar que los ejemplos de código se compilen y ejecuten

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Lint de Markdown**: Comprobar la coherencia del formato

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Pruebas de proyectos de ejemplo

Cada ejemplo específico de un lenguaje incluye su propio método de prueba:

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

- Usa un lenguaje claro y adecuado para principiantes
- Incluye ejemplos de código en varios lenguajes cuando corresponda
- Sigue las prácticas recomendadas de Markdown:
  - Usa encabezados al estilo ATX (sintaxis `#`)
  - Usa bloques de código delimitados con identificadores de lenguaje
  - Incluye texto alternativo descriptivo para las imágenes
  - Mantén una longitud razonable de las líneas (sin límite estricto, pero usa el sentido común)

### Estilo de los ejemplos de código

#### TypeScript/JavaScript
- Usa módulos ES (`import`/`export`)
- Sigue las convenciones del modo estricto de TypeScript
- Incluye anotaciones de tipos
- Usa como destino ES2022

#### Python
- Sigue las pautas de estilo PEP 8
- Usa sugerencias de tipos cuando corresponda
- Incluye cadenas de documentación para funciones y clases
- Usa las características modernas de Python (3.10+, la versión mínima compatible con el SDK `mcp`)

#### Java
- Sigue las convenciones de Spring Boot
- Usa las características de Java 21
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

1. El flujo de trabajo de traducción (`.github/workflows/co-op-translator.yml`)
2. La traducción automatizada de todos los archivos Markdown en inglés
3. La localización de imágenes según sea necesario

### No se requiere ningún proceso de compilación

Este repositorio contiene principalmente documentación en Markdown. No se necesita ningún paso de compilación para el contenido básico del plan de estudios.

### Implementación de proyectos de ejemplo

Los proyectos de ejemplo individuales pueden incluir instrucciones de implementación:
- Consulta `03-GettingStarted/09-deployment/` para obtener instrucciones de implementación del servidor MCP
- Ejemplos de implementación en Azure Container Apps en `11-MCPServerHandsOnLabs/`

## Pautas para contribuir

### Proceso de solicitud de incorporación de cambios

1. **Bifurcar y clonar**: Bifurca el repositorio y clona tu bifurcación localmente
2. **Crear una rama**: Usa nombres descriptivos para las ramas (p. ej., `fix/typo-module-3`, `add/python-example`)
3. **Realizar cambios**: Edita únicamente archivos Markdown en inglés (no las traducciones)
4. **Probar localmente**: Comprueba que Markdown se muestre correctamente
5. **Enviar la solicitud de incorporación de cambios**: Usa títulos y descripciones claros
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

- No edites directamente los archivos del directorio `translations/`
- No edites el directorio `translated_images/`
- No agregues archivos binarios grandes sin conversarlo previamente
- No cambies los archivos del flujo de trabajo de traducción sin coordinarlo

## Notas adicionales

### Mantenimiento del repositorio

- **Registro de cambios**: Todos los cambios importantes se documentan en `changelog.md`
- **Guía de estudio**: Usa `study_guide.md` para consultar la descripción general de navegación del plan de estudios
- **Plantillas de problemas**: Usa las plantillas de problemas de GitHub para informar errores y solicitar funcionalidades
- **Código de conducta**: Todos los colaboradores deben seguir el Código de conducta de código abierto de Microsoft

### Ruta de aprendizaje

Sigue los módulos en orden secuencial (00-12) para un aprendizaje óptimo:
1. **00-02**: Fundamentos (Introducción, Conceptos básicos, Seguridad)
2. **03**: Primeros pasos con implementación práctica
3. **04-05**: Implementación práctica y temas avanzados
4. **06-10**: Comunidad, prácticas recomendadas y aplicaciones del mundo real
5. **11**: Laboratorios integrales de integración de bases de datos (13 laboratorios secuenciales)
6. **12**: Herramientas para el desarrollo de MCP

### Recursos de soporte

- **Documentación**: https://modelcontextprotocol.io/
- **Especificación**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Comunidad**: https://github.com/orgs/modelcontextprotocol/discussions
- **Discord**: Servidor de Discord de Microsoft Foundry
- **Cursos relacionados**: Consulta README.md para ver otras rutas de aprendizaje de Microsoft

### Solución de problemas comunes

**P: Mi solicitud de incorporación de cambios no supera la verificación de traducción**
R: Asegúrate de haber editado únicamente archivos Markdown en inglés en los directorios de módulos raíz, no las versiones traducidas.

**P: ¿Cómo agrego un nuevo idioma?**
R: La compatibilidad con idiomas se gestiona mediante el flujo de trabajo co-op-translator. Abre un problema para conversar sobre la incorporación de nuevos idiomas.

**P: Los ejemplos de código no funcionan**
R: Asegúrate de haber seguido las instrucciones de configuración en el README del ejemplo específico. Comprueba que tengas instaladas las versiones correctas de las dependencias.

**P: Las imágenes no se muestran**
R: Comprueba que las rutas de las imágenes sean relativas y usen barras diagonales. Las imágenes deben estar en el directorio `images/` o en `translated_images/` para las versiones localizadas.

### Consideraciones de rendimiento

- El flujo de trabajo de traducción puede tardar varios minutos en completarse
- Las imágenes grandes deben optimizarse antes de confirmarlas
- Mantén los archivos Markdown individuales enfocados y de un tamaño razonable
- Usa enlaces relativos para mejorar la portabilidad

### Gobernanza del proyecto

Este proyecto sigue las prácticas de código abierto de Microsoft:
- Licencia MIT para el código y la documentación
- Código de conducta de código abierto de Microsoft
- Se requiere un CLA para contribuir
- Problemas de seguridad: Sigue las pautas de SECURITY.md
- Soporte: Consulta SUPPORT.md para obtener recursos de ayuda

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->