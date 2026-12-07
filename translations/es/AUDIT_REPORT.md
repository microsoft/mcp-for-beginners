# Auditoría de validación del plan de estudios MCP

> **Línea base histórica, 2 de diciembre de 2026:** Este informe parcial conserva el
> instantáneas originales de la auditoría y los resultados de muestra; no es un informe de estado de migración actual
> ni una autorización de seguridad. Consulte el
> [informe de remediación](./REMEDIATION_REPORT.md) para los cambios posteriores, la
> cobertura de verificación y los bloqueadores restantes. Ese informe complementario se está
> entregando por separado en [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> su enlace relativo requiere que ese PR se integre.
>
> **Corrección, 3 de diciembre de 2026:** La inspección de la auditoría coordinadora del
> estado real de cada registro determinó que ambas exportaciones de 185 registros contenían
> **184 alertas abiertas** (21 críticas, 45 altas, 96 medias, 22 bajas) y una alerta media
> ya corregida el 23 de octubre, antes de esta auditoría. Una consulta
> paginada independiente confirmó estos estados. El banner de notificación con el recuento 184 era
> correcto; 185 registros devueltos no significaban 185 alertas abiertas. No se acreditó ningún cierre en vivo
> a los parches propuestos. Las cifras originales abajo se conservan
> como informe histórico, no como totales corregidos del estado actual; consulte el
> [informe de remediación](./REMEDIATION_REPORT.md) para la conciliación final.
> Alertas de Dependabot descartadas
> alertas, alertas abiertas de análisis de código y avisos del repositorio devolvieron
> cero; estos conteos no establecen la cobertura del escáner. El escaneo de secretos
> devolvió HTTP 404, y la configuración de seguridad devolvió HTTP 403/404, por lo que esos
> siguen **NO VERIFICADOS**. Los parches en PR abiertos no son cierres en vivo de alertas.

## Resumen ejecutivo

**Estado: parcial; no es una autorización de seguridad.** Esta auditoría comenzó desde
`main` at `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` el 2 de diciembre de,
2026. Se excluyeron las traducciones generadas y las imágenes traducidas.
Las descripciones de las correcciones se refieren a las solicitudes de extracción preparadas, no a los cambios ya
fusionados en `main`.

La especificación actual sigue siendo **2026-07-28**. Varios ejemplos probados
usan esa revisión; ocho servidores JavaScript/TypeScript probados todavía negocian
2025-11-25. Esos son ejemplos de compatibilidad heredada, no
implementaciones del protocolo actual.

Ambas instantáneas paginadas de GitHub contienen **185 alertas abiertas de Dependabot**.
No se descartaron alertas, no se fusionaron solicitudes de extracción y ningún secreto fue
rotado. El escaneo de secretos fue inaccesible; una respuesta vacía de alertas de análisis de código
no establece que CodeQL cubra el repositorio.

| Severidad | En vivo antes | En vivo después | Recientemente fuera del rango original localmente | Ya claro en main auditado | Aún afectado o no actualizado localmente |
|---|---:|---:|---:|---:|---:|
| Crítica | 21 | 21 | 4 | 2 | 15 |
| Alta | 45 | 45 | 36 | 0 | 9 |
| Media | 97 | 97 | 89 | 1 | 7 |
| Baja | 22 | 22 | 20 | 0 | 2 |
| Total | 185 | 185 | 149 | 3 | 33 |

Estos son **recuentos de instancias de alerta**, no vulnerabilidades únicas. Las comparaciones de rango locales
no son resoluciones de GitHub, ni un escaneo exhaustivo de avisos nuevo
ni prueba de explotabilidad. Los recuentos de GitHub permanecen sin cambios hasta que
los mantenedores fusionen los cambios aplicables y GitHub recalcule las alertas.

El informe complementario restringido contiene el Registro de Alertas de 185 filas, la versión original
y las comparaciones de la versión final, identificadores de avisos, grupos de corrección, bloqueadores individuales
y el inventario completo. Los exportes de alertas autenticados sin procesar y
los candidatos redactados del escaneo de secretos están deliberadamente **NO INCLUIDOS EN ESTE
repositorio público**, de conformidad con [SECURITY.md](./SECURITY.md).
El informe complementario y la evidencia de comandos se mantienen con la sesión de auditoría.

## Línea base

Las fuentes oficiales se comprobaron el **2026-12-02 UTC**. Una versión de paquete no es una
versión de protocolo, y un anuncio de lanzamiento no demuestra que existan compilaciones de muestra.

| Componente | Última estable observada | Fuente y calificación |
|---|---|---|
| MCP specification | 2026-07-28 | [Especificación](https://modelcontextprotocol.io/specification), [lanzamiento](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [registro de cambios](https://modelcontextprotocol.io/specification/2026-07-28/changelog). El historial paginado de lanzamientos completo no contenía una versión o RC más reciente; 2026-07-28-RC precede la versión final. |
| Python `mcp` | 2.3.0 | [Lanzamiento oficial](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 o posterior. |
| TypeScript split SDK | 2.4.0 | [Lanzamiento oficial](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core, and server-legacy have separate packages. Node adapter release is 2.1.2. |
| TypeScript monolithic `@modelcontextprotocol/sdk` | 1.32.2 | [Lanzamiento oficial](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). No instale un SDK monolítico inexistente 2.4.0. |
| C# `ModelContextProtocol` | 2.4.0 | [Lanzamiento oficial](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). La ejecución en tiempo de ejecución no ha sido verificada aquí. |
| Java SDK | 2.2.0 | [Lanzamiento oficial](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Lanzamiento oficial](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI y el SDK de Java subyacente tienen números de versión diferentes. |
| Rust `rmcp` | 3.12.1 | [Lanzamiento oficial](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | No presente | No se encontraron manifiestos de dependencias de Go rastreados en los módulos en inglés auditados. |
| MCP Inspector | versión 2.17.0 | [Lanzamiento oficial](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). El espejo npm configurado reportó 2.16.0; la paridad de publicación y la ejecución de Inspector 2.17.0 están **SIN VERIFICAR**. |
| Authorization | 2026-07-28 | [Requisitos oficiales de autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Security best practices | 2026-07-28 | [Guía oficial de seguridad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Registro de alertas

El registro restringido tiene una fila por cada alerta activa, incluyendo origen,
número, GHSA/CVE, severidad y puntuación CVSS proporcionada, paquete, ecosistema, manifiesto,
módulo, rango afectado, versión parcheada, relación de dependencia y alcance,
PR de Dependabot, antigüedad en días UTC, versiones base, versiones finales, y disposición.
Los campos faltantes están etiquetados como **SIN VERIFICAR**, no inferidos.

La exportación incluye todas las páginas de alertas de Dependabot abiertas y descartadas, abiertas
de análisis de código y avisos del repositorio. Ambas instantáneas devolvieron:

| Origen | Resultado observado |
|---|---|
| Alertas abiertas de Dependabot | 185: 179 npm, 2 pip, 4 Rust |
| Alertas de Dependabot descartadas | 0 |
| Alertas abiertas de análisis de código | 0; la habilitación del escáner y la cobertura de lenguajes no verificadas |
| Alertas abiertas de detección de secretos | **SIN VERIFICAR: HTTP 404**, deshabilitadas o inaccesibles |
| Avisos de seguridad del repositorio | 0 |
| PRs abiertas de Dependabot | 0; no hay PRs de Dependabot para revisar o fusionar |

Tres alertas activas están obsoletas con respecto a los archivos de bloqueo `main` auditados. El
apéndice restringido registra evidencia exacta y recomienda el recálculo antes de
considerar una desestimación `inaccurate`. No se les atribuye a estas correcciones.
Los otros grupos no resueltos tienen un rol de propietario nombrado, un bloqueo explícito y
una mitigación interina; el repositorio no ha asignado un propietario individual.

### Pull requests preparados

| Alcance | Solicitud de extracción | Instancias originales de alerta recién abordadas | Límites |
|---|---|---:|---|
| Módulo 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Las 12 pruebas de autenticación pasan; esto no es una afirmación de npm-audit limpia. |
| Módulo 03 npm y calculadoras | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Dos comandos de prueba de marcador de posición fallan; la instalación limpia de basic-host está bloqueada; la migración del SDK heredado está incompleta. |
| Módulo 10 bloqueos de laboratorio | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | También se eliminaron dos entradas huérfanas de bloqueo ya parcheadas; no se ejecutaron acciones externas de Git/desktop. |

Se utilizó la resolución nativa del gestor de paquetes. Se conservaron los valores de integridad SHA512 existentes
para artefactos npm sin cambios. Los archivos de bloqueo de Python preservan sus
URL de artefactos públicos y hashes originales; sus grafos de dependencia coinciden con la regeneración nativa de `uv`.
No se introdujeron intencionadamente URL de registro específicas de espejo.
El Módulo 04 no tiene cambio neto en dependencias: la actualización intentada no resolvió
sus alertas restantes.

## Inventario

El inventario estático contiene **77 raíces candidatas de muestras/laboratorio** y **46
manifiestos de dependencias** en los módulos 00 a 12. Algunas raíces son lecciones paraguas
o laboratorios con código incrustado; esto no es una afirmación de 77 aplicaciones
ejecutables de forma independiente ni una enumeración exhaustiva de cada fragmento delimitado.

<!-- audit:inventory-summary -->

| Tipo detectado | Raíces candidatas |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/fragmentos incrustados | 16 |
| Cuaderno | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

El inventario restringido proporciona los campos solicitados por raíz: módulo, ruta,
idioma, entorno de ejecución declarado, declaración del SDK MCP y versión resuelta cuando
esté disponible, versiones de protocolo mencionadas y observadas, señales de transporte, estado de revisión de autenticación,
detección de pruebas, estado de revisión del README/pasos de ejecución y recuentos de alertas
por severidad. Las coincidencias de palabras clave no son prueba explícita de autorización correcta
o del comportamiento de transporte.

### Fijaciones y decisiones de compatibilidad

- Los paquetes modulares actuales de TypeScript en la muestra de autenticación se resuelven a SDK 2.4.0;
  sus rangos en el manifiesto son compatibles con esa rama estable.
- Los ejemplos monolíticos probados del SDK 1.x siguen siendo heredados. Mantenga sus etiquetas hasta que
  las importaciones, APIs, manifiestos, clientes y verificaciones de protocolo migren juntos; una
  una compilación de TypeScript exitosa por sí sola es insuficiente.
- El tope `<2` del estudio de caso en Python protege Chainlit/Semantic Kernel
  compatibilidad. Una resolución restringida reciente pasó `pip-audit`. Quitar
  el tope sin probar la integración es **SIN VERIFICAR**.
- Las declaraciones de Rust `rmcp` 2.1.0 están rezagadas respecto a la 3.12.1 estable. Los ejemplos de Java que usan Spring
  AI 2.0.2 están por detrás de 2.1.0. La compatibilidad y la remediación bajo esas restricciones
  requieren sus cadenas de herramientas faltantes; no se aplicó ninguna actualización mayor no probada.
- Las declaraciones de C# en 2.4.0 coinciden con la línea base observada del SDK, pero la restauración de paquetes,
  las compilaciones, pruebas y la ejecución del protocolo siguen **SIN VERIFICAR**.
- Las dependencias del Inspector incluyen componentes del SDK más antiguos y de prelanzamiento. La
  discrepancia del espejo impide afirmar que el Inspector más reciente fue instalado.

El apéndice restringido incluye el índice de pines por línea de código y las decisiones.
Las menciones en prosa no se tratan automáticamente como topes de dependencia impuestos.

## Conformidad con la especificación

Los estados a continuación se aplican a la **evidencia citada**, no a cada ocurrencia en el
repositorio. La documentación correcta es distinta de la conformidad en tiempo de ejecución.

<!-- audit:conformance -->

| Requisito | Evaluación | Evidencia de archivo/línea | Calificación |
|---|---|---|---|
| Núcleo sin estado y metadatos de solicitud | Correcto en la guía; persiste código heredado | `01-CoreConcepts/mcp-2026-07-28.md:73` | Siete comprobaciones modernas de descubrimiento en Python pasaron; ocho objetivos JS/TS probados aún usan el handshake heredado. |
| Errores de descubrimiento y de versión | Correcto en la guía y en el subconjunto moderno probado | `01-CoreConcepts/mcp-2026-07-28.md:73` | Siete objetivos rechazaron una versión no compatible con -32022. |
| Encabezados de enrutamiento y eliminación de GET/reanudabilidad | Correcto en la guía; otras muestras HTTP SIN VERIFICAR | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Las pruebas HTTP de autenticación pasan; no hay una afirmación de conformidad HTTP para todo el repositorio. |
| Solicitudes y respuestas de entrada MRTR | Ejemplo incorrecto corregido | `01-CoreConcepts/mcp-2026-07-28.md:106` | El ejemplo ahora usa method/params y un esquema de objeto; InputRequiredResult validado contra los tipos de MCP 2.3.0. |
| resultType requerido | Se añadió explicación faltante; el subconjunto probado es correcto | `01-CoreConcepts/mcp-2026-07-28.md:135` | Todas las respuestas de humo modernas exitosas observadas están completas. |
| Eliminado ping y logging/setLevel | Se añadió explicación faltante | `01-CoreConcepts/mcp-2026-07-28.md:151` | Nivel de registro por solicitud documentado; la ausencia de estos métodos no fue probada exhaustivamente. |
| Tareas y extensiones | Correcto en la guía; etiquetas del estudio corregidas | `01-CoreConcepts/mcp-2026-07-28.md:170` | Las integraciones experimentales de Tasks no se ejecutaron completamente. |
| Campos de caché y listas deterministas | Explicación incompleta corregida; se observó el subconjunto probado | `01-CoreConcepts/mcp-2026-07-28.md:144` | Se inspeccionaron respuestas de humo modernas cacheables; las listas repetidas de herramientas conservaron el orden dentro de cada proceso. |
| Error de recurso faltante -32602 | Correcto en la guía; la cobertura de errores en tiempo de ejecución SIN VERIFICAR | `01-CoreConcepts/mcp-2026-07-28.md:225` | No se afirma que se haya ejercitado la rama de recurso faltante de cada servidor. |
| 3.14 Sampling | Aviso de desaprobación y reemplazo corregidos | `03-GettingStarted/14-sampling/README.md:4` | Las llamadas de reemplazo respaldadas por el proveedor están SIN VERIFICAR sin credenciales. |
| 5.4 Roots | Aviso de desaprobación y reemplazo corregidos | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Roots explícitamente no son un mecanismo de control de acceso. |
| 5.6 Sampling | Aviso de desaprobación y reemplazo corregidos | `05-AdvancedTopics/mcp-sampling/README.md:4` | Ejemplos de ajuste/proveedor no se ejecutaron exhaustivamente. |
| Explicit cross-call handles | Correcto en la guía; se añadió una aclaración sobre la autorización | `01-CoreConcepts/mcp-2026-07-28.md:93` | Vinculación del llamador, autorización por operación, caducidad y revocación documentados. |
| Host/client/server/model terminology | Correcto en definiciones centrales muestreadas; revisión global SIN VERIFICAR | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Un host crea componentes cliente; la intención del modelo no constituye por sí misma una implementación de transporte MCP. |

<!-- /audit:conformance -->

Siete objetivos Python aceptaron el descubrimiento 2026-07-28 y rechazaron una versión no compatible
con `-32022`; ocho objetivos JavaScript/TypeScript negociaron el equivalente
en su lugar. Las solicitudes repetidas `tools/list` tenían un orden estable dentro de
cada proceso probado. Esto no demuestra el orden entre instancias ni todos
los escenarios de la suite de conformidad.

## Resultados de la muestra

**APROBADO** abajo significa que la comprobación nombrada pasó, no que cada
escenario de extremo a extremo solicitado haya pasado. **CORREGIDO** identifica un defecto reproducido y corregido
. **FALLA** significa que una comprobación ejecutada falló. **BLOQUEADO** significa que la
cobertura requerida está incompleta. Sigue la matriz completa por raíz.

<!-- audit:sample-results -->

| Raíz | Comprobaciones ejecutadas | Estado | Calificación |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm bundle APROBADO | BLOQUEADO | Las comprobaciones de compilación/instalación pasaron; la cobertura completa de muestras/integración sigue incompleta |
| `03-GettingStarted/01-first-server/solution/dotnet` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/01-first-server/solution/java` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/01-first-server/solution/python` | stdio APROBADO (2026-07-28) | BLOQUEADO | La prueba de humo de stdio pasó; no es una validación completa de README/cloud/HTTP |
| `03-GettingStarted/01-first-server/solution/rust` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/01-first-server/solution/typescript` | npm bundle APROBADO; stdio APROBADO (2025-11-25) | BLOQUEADO | La prueba de humo de stdio pasó; no es una validación completa de README/cloud/HTTP |
| `03-GettingStarted/02-client` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/02-client/solution/dotnet` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/02-client/solution/java` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/02-client/solution/python` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/02-client/solution/rust` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/02-client/solution/server` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/02-client/solution/typescript` | npm bundle APROBADO; stdio APROBADO (2025-11-25) | BLOQUEADO | La prueba de humo de stdio pasó; no es una validación completa de README/cloud/HTTP |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/03-llm-client/solution/java` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/03-llm-client/solution/python` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/03-llm-client/solution/rust` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm bundle APROBADO; stdio APROBADO (2025-11-25) | BLOQUEADO | La prueba de humo de stdio pasó; no es una validación completa de README/cloud/HTTP |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio APROBADO (2026-07-28) | BLOQUEADO | La prueba de humo de stdio pasó; no es una validación completa de README/cloud/HTTP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm bundle APROBADO; stdio APROBADO (2025-11-25) | BLOQUEADO | La prueba de humo de stdio pasó; no es una validación completa de README/cloud/HTTP |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/06-http-streaming/solution/python` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/10-advanced/code/python` | stdio APROBADO (2026-07-28) | BLOQUEADO | La prueba de humo de stdio pasó; no es una validación completa de README/cloud/HTTP |
| `03-GettingStarted/10-advanced/code/typescript` | npm bundle FALLA | FALLA | La compilación pasó; la prueba declarada es un marcador de posición con fallo |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm bundle APROBADO | BLOQUEADO | Las comprobaciones de compilación/instalación pasaron; la cobertura completa de muestras/integración sigue incompleta |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm bundle APROBADO | BLOQUEADO | Las comprobaciones de compilación/instalación pasaron; la cobertura completa de muestras/integración sigue incompleta |
| `03-GettingStarted/11-simple-auth/solution/python` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm bundle APROBADO | BLOQUEADO | Las comprobaciones de compilación/instalación pasaron; la cobertura completa de muestras/integración sigue incompleta |
| `03-GettingStarted/14-sampling/code/python` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/14-sampling/solution/python` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm bundle FALLA | FALLA | La compilación pasó; la prueba declarada es un marcador de posición con fallo |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm bundle FALLA | BLOQUEADO | La instalación limpia está bloqueada por un artefacto espejo requerido no disponible |
| `03-GettingStarted/samples/csharp/src` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/samples/java/calculator` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/samples/javascript` | npm bundle APROBADO; stdio APROBADO (2025-11-25) | CORREGIDO | Falla del protocolo stdout reproducida y corregida; las regresiones de aritmética y división por cero pasan |
| `03-GettingStarted/samples/python` | stdio APROBADO (2026-07-28); 2 pruebas pytest y comprobaciones directas de protocolo/función APROBADAS | APROBADO | Las comprobaciones stdio de la calculadora pasaron; no es una certificación general de conformidad |
| `03-GettingStarted/samples/rust` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `03-GettingStarted/samples/typescript` | npm bundle APROBADO; stdio APROBADO (2025-11-25) | CORREGIDO | Falla del protocolo stdout reproducida y corregida; las regresiones de aritmética y división por cero pasan |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `04-PracticalImplementation/samples/java/containerapp` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `04-PracticalImplementation/samples/javascript` | npm bundle APROBADO; stdio APROBADO (2025-11-25) | BLOQUEADO | La prueba de humo de stdio pasó; no es una validación completa de README/cloud/HTTP |
| `04-PracticalImplementation/samples/python` | stdio APROBADO (2026-07-28) | BLOQUEADO | La prueba de humo de stdio pasó; no es una validación completa de README/cloud/HTTP |
| `04-PracticalImplementation/samples/typescript` | npm bundle APROBADO; stdio APROBADO (2025-11-25) | BLOQUEADO | La prueba de humo de stdio pasó; no es una validación completa de README/cloud/HTTP |
| `05-AdvancedTopics` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `05-AdvancedTopics/mcp-oauth2-demo` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `05-AdvancedTopics/web-search-mcp` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `08-BestPractices/reliability-sidecars/python` | 6 casos de unittest APROBADOS | APROBADO | Ejercicio documentado de fiabilidad local probado; no se reclama integración con un servicio alojado |
| `09-CaseStudy/docs-mcp/solution/python` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio APROBADO (2026-07-28) | BLOQUEADO | La prueba de humo de stdio pasó; no es una validación completa de README/cloud/HTTP |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm bundle APROBADO | BLOQUEADO | Las comprobaciones de compilación/instalación pasaron; la cobertura completa de muestras/integración sigue incompleta |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOQUEADO (2026-07-28) | BLOQUEADO | El descubrimiento/clima simulado pasó; las herramientas externas Git y VS Code deliberadamente no fueron invocadas |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm bundle APROBADO | BLOQUEADO | Las comprobaciones de compilación/instalación pasaron; la cobertura completa de muestras/integración sigue incompleta |
| `11-MCPServerHandsOnLabs/00-Introduction` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `11-MCPServerHandsOnLabs/01-Architecture` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `11-MCPServerHandsOnLabs/02-Security` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `11-MCPServerHandsOnLabs/03-Setup` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `11-MCPServerHandsOnLabs/04-Database` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Tiempo de ejecución SIN VERIFICAR; solo inventario estático | BLOQUEADO | Se requiere una configuración limpia solo con README; las llamadas en tiempo de ejecución/herramientas o integraciones no se ejercitaron completamente |
| `11-MCPServerHandsOnLabs/06-Tools` | Tiempo de ejecución NO VERIFICADO; solo inventario estático | BLOQUEADO | Requiere una configuración limpia solo con el README, llamadas en tiempo de ejecución/herramientas, o integraciones no completamente probadas |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | Tiempo de ejecución NO VERIFICADO; solo inventario estático | BLOQUEADO | Requiere una configuración limpia solo con el README, llamadas en tiempo de ejecución/herramientas, o integraciones no completamente probadas |
| `11-MCPServerHandsOnLabs/08-Testing` | Tiempo de ejecución NO VERIFICADO; solo inventario estático | BLOQUEADO | Requiere una configuración limpia solo con el README, llamadas en tiempo de ejecución/herramientas, o integraciones no completamente probadas |
| `11-MCPServerHandsOnLabs/09-VS-Code` | Tiempo de ejecución NO VERIFICADO; solo inventario estático | BLOQUEADO | Requiere una configuración limpia solo con el README, llamadas en tiempo de ejecución/herramientas, o integraciones no completamente probadas |
| `11-MCPServerHandsOnLabs/10-Deployment` | Tiempo de ejecución NO VERIFICADO; solo inventario estático | BLOQUEADO | Requiere una configuración limpia solo con el README, llamadas en tiempo de ejecución/herramientas, o integraciones no completamente probadas |
| `11-MCPServerHandsOnLabs/11-Monitoring` | Tiempo de ejecución NO VERIFICADO; solo inventario estático | BLOQUEADO | Requiere una configuración limpia solo con el README, llamadas en tiempo de ejecución/herramientas, o integraciones no completamente probadas |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | Tiempo de ejecución NO VERIFICADO; solo inventario estático | BLOQUEADO | Requiere una configuración limpia solo con el README, llamadas en tiempo de ejecución/herramientas, o integraciones no completamente probadas |

<!-- /audit:sample-results -->

### Comandos y salida observada

| Verificación | Comandos | Evidencia observada |
|---|---|---|
| Verificaciones de proyectos npm | En cada uno de los 17 proyectos: `npm ci --ignore-scripts --no-audit --no-fund`, declared build, declared tests where present | 14 paquetes de comandos pasaron, 3 fallaron. La mayoría de los proyectos no tienen pruebas. Los scripts de ciclo de vida se desactivaron deliberadamente, así que esto no es la ejecución literal de cada procedimiento de configuración del README. |
| Regresión de la calculadora | JavaScript `npm test`; TypeScript `npm test` compilan y luego ejecutan la prueba compartida | Ambos pasaron. Antes de la corrección, el texto de inicio en stdout provocaba que el análisis JSON fallara. Se verificaron las cuatro herramientas aritméticas y la división por cero. |
| Autenticación TypeScript | `npm run build` y `npm test` | Compilación y 12 pruebas pasaron. No se probó el inicio de sesión con un proveedor de autorización externo. |
| Calculadora Python | `python -m pytest -q`; existing `test_calculator.py` | Pasaron dos pruebas pytest y comprobaciones directas de protocolo/función. |
| Sidecar de fiabilidad | `python -m unittest discover` en su directorio de ejemplo | Seis pruebas pasaron, incluidos casos de fallo/reinicio/concurrencia. |
| Prueba rápida del protocolo stdio | `smoke-stdio.py` local de sesión inicia cada servidor y envía JSON-RPC | 14 PASAN, 1 BLOQUEADO. Se ejercitaron el descubrimiento o la inicialización heredada, los listados repetidos de herramientas, las llamadas a herramientas seguras revisadas, y los recursos/plantillas y avisos expuestos. Se inspeccionaron los campos modernos requeridos `resultType` y los campos de caché. |
| Sintaxis de Python | Analizar todos los archivos Python en inglés rastreados con `ast.parse` | 39 archivos analizados. Esto no establece la corrección en tiempo de ejecución. |
| Restauración de locks del laboratorio | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Ambos locks canónicos finales restaurados; 38 paquetes cada uno. Las comprobaciones rápidas usaron estos entornos de laboratorio exactos. |

Los avanzados proyectos my-app de TypeScript y MCP Apps se compilan, pero sus
scripts de prueba declarados son marcadores de posición que fallan. Basic-host no puede completar una
instalación limpia porque el mirror configurado devuelve 404 para un artefacto requerido.
No elimine silenciosamente estas fallas ni declare las muestras como totalmente probadas.

Node 24.23.0 y Python 3.13.14 se usaron en herramientas de auditoría aisladas. El host
tenía un runtime de .NET pero no el SDK de .NET, y no tenía toolchain de Java/Maven ni de Rust/Cargo.
Esas compilaciones, pruebas, escáneres nativos y comprobaciones de protocolos en vivo están **NO VERIFICADAS**.
No se realizaron cambios globales en el entorno de ejecución en la máquina compartida.

Código respaldado en la nube, retiro/disponibilidad de despliegue de modelos, configuración de Azure,
flujos de proveedores OAuth en vivo, aislamiento RLS de base de datos, interacción con VS Code
y el comportamiento HTTP fuera de las pruebas de autenticación permanecen **NO VERIFICADOS**.
No se suministraron credenciales. No se debe asumir que los alias de despliegue sean
IDs de modelo canónicos. No todos los fragmentos del README fueron compilados o comparados con
su implementación, y no se agregaron pruebas rápidas faltantes en todos los laboratorios.

## Hallazgos de seguridad

### Revisión de contenido

La [guía de seguridad de origen](./02-Security/mcp-security-best-practices.md)
ya cubre validación de audiencia de tokens, sin paso directo, handles vinculados al llamador,
principio de mínimos privilegios, límites de entrada, cambios en la definición de herramientas, y consentimiento de proxy.
La [muestra de autenticación](./02-Security/samples/cimd-dcr-auth/README.md) distingue
la validación del servidor de recursos de las responsabilidades del cliente/servidor de autorización,
prefiere CIMD, documenta controles PKCE y SSRF, y ha ejercitado pruebas de JWT y
scope tests. Estas observaciones no constituyen una revisión completa de cada fragmento de seguridad.

<!-- audit:security-coverage -->

| Tema | Evaluación | Evidencia archivo/línea |
|---|---|---|
| OAuth 2.1 / PKCE | Presente en la configuración de autenticación; flujo con proveedor en vivo NO VERIFICADO | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadatos de recursos protegidos e indicadores de recurso | Presente en la guía de autenticación; interoperabilidad entre proveedores NO VERIFICADA | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Validación de audiencia / sin paso directo | Presente; las pruebas JWT/scope pasan en la muestra de autenticación | `02-Security/mcp-security-best-practices.md:42` |
| Validación de issuer RFC 9207 | Regla condicional de issuer faltante corregida; flujo de cliente en navegador NO VERIFICADO | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD preferido / DCR obsoleto | Presente; clasificación de mecanismos probada | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Confused deputy | Presente; implementación completa de proxy NO VERIFICADA | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Documentado como responsabilidad del servidor de autorización; amplitud de la implementación NO VERIFICADA | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Secuestro de sesiones y handles | Presente para handles; todas las sesiones heredadas retenidas NO VERIFICADAS | `02-Security/mcp-security-best-practices.md:56` |
| Inyección de prompts, envenenamiento y rug pulls | Controles de límites/cambio de metadatos presentes; eficacia NO VERIFICADA | `02-Security/mcp-security-best-practices.md:76` |
| Principio de menor privilegio y validación de entrada | Presente; no prueba de que cada ejemplo incrustado los haga cumplir | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / DNS rebinding | NO VERIFICADO en todos los ejemplos HTTP | `03-GettingStarted/11-simple-auth/README.md:235` |
| Manejo de secretos y registro de tokens/PII | Cobertura parcial del escáner; historial y todas las rutas de registro NO VERIFICADAS | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID y RLS de base de datos | Texto seleccionado inspeccionado; aislamiento de inquilinos y flujo de identidad en vivo NO VERIFICADO | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

El texto didáctico corregido explica el rechazo condicional por falta de `iss`,
el estado MRTR protegido por integridad, y la autorización en cada operación de handle.
La base de datos, OAuth avanzado, Entra ID y otros ejemplos grandes incrustados
todavía necesitan revisión semántica en tiempo de ejecución y línea por línea. No se afirma que
toda la autorización, shell, SQL, rutas de archivos, Origin, registro de tokens o manejo de PII
sea segura.

### Cobertura de revisión de código

La herramienta auxiliar de revisión de seguridad disponible en este entorno solo aceptó archivos cambiados
y rechazó la revisión de la línea base cuando el diff inicial estaba vacío. Por lo tanto
su respuesta de diff vacío **no** es una evaluación de vulnerabilidades de la línea base.
No se afirma ninguna nueva vulnerabilidad de la línea base confirmada de forma independiente.

| # | Severidad | Archivo | Líneas | Vulnerabilidad | Confianza |
|---|----------|------|-------|---------------|------------|

Una tabla vacía registra **revisión de línea base incompleta**, no riesgo cero del repositorio.
Las alertas de dependencias conocidas están totalmente enumeradas en el Registro de Alertas restringido.
Los hallazgos de código potencialmente sensibles deben seguir las pautas de MSRC, no como issues públicos.

### Escáneres de dependencias y secretos

| Escáner | Resultado | Límites de cobertura |
|---|---|---|
| `npm audit --package-lock-only --json` | Intentado para los 17 manifiestos npm; ampliamente bloqueado por HTTP 429 en el servicio de auditoría configurado | Una auditoría posterior exitosa del proyecto de autenticación aún informa una asesoría conocida sin resolver. El acceso directo al registro falló TLS. El fallo no es un resultado de cero vulnerabilidades; la cobertura de nuevas asesorías permanece no verificada. |
| `pip-audit` | No se conocen vulnerabilidades en los cinco objetivos de manifiesto/resolución de Python revisados | Entorno de la calculadora, requisitos avanzados, requisitos de estudio de caso restringidos, y ambos entornos de laboratorio congelados exactos. El pip inicialmente desactualizado de las herramientas fue actualizado dentro del entorno aislado y re-auditado. Estas son resoluciones recientes o comprobaciones de entorno exacto según lo identificado, no un escaneo de todos los locks históricos. |
| NuGet native scan | **NO VERIFICADO** | `dotnet list package --vulnerable --include-transitive` requiere el SDK ausente. |
| OWASP dependency-check | **NO VERIFICADO** | Herramientas de Java/Maven ausentes. |
| `cargo audit` | **NO VERIFICADO** | Herramientas de Rust/Cargo ausentes. Permanecen documentadas cuatro alertas de Rust. |
| `govulncheck` | No aplicable | No se detectaron manifiestos Go. |
| Gitleaks 8.30.1 | Tres candidatos redactados en el árbol de trabajo | La triage privada identificó una sustitución de shell no secreta y dos JWTs de documentación caducados. La validez de la firma y la aceptación actual de esos tokens permanecen no verificadas; ninguno está confirmado como una credencial activa. Traducciones generadas, dependencias y builds excluidos. No se escaneó el historial de Git. |

No se estableció ninguna nueva asesoría de aplicación confirmada más allá del registro en vivo
por los escaneos suplementarios completados. Escaneos nativos incompletos significan que esto no es
prueba de que GitHub encontró todos los problemas. Si un candidato es una credencial real, trátela
como comprometida: el propietario debe rotarla inmediatamente y decidir sobre reescritura del historial.
No copie los valores de tokens en issues, PRs, o en este informe.

### Configuración de seguridad del repositorio

Solo se inspeccionaron las configuraciones; no se cambió ninguna.

| Configuración | Observación | Acción recomendada |
|---|---|---|
| Dependabot alerts | Acceso de lectura funcional a 185 alertas en vivo; endpoint de settings HTTP 404 | Un administrador debe confirmar la configuración y permitir el recálculo después de las fusiones. |
| Security updates | **NO VERIFICADO: HTTP 404** | Se requiere verificación por parte del administrador; la ausencia de PRs abiertos de Dependabot no es evidencia de que las actualizaciones estén deshabilitadas. |
| Version updates | No se encontraron `.github/dependabot.yml` o `.yaml` rastreados | Agregue cobertura para cada directorio de manifiesto y ecosistema después de la revisión del mantenedor. |
| CodeQL default setup/languages | **NO VERIFICADO: HTTP 403**, se requiere autorización de administrador; no se encontró workflow de CodeQL rastreado | Confirme la configuración real y la cobertura para los lenguajes presentes. |
| Secret scanning/push protection | **NO VERIFICADO**: endpoint de alertas 404, configuraciones de seguridad del repositorio ausentes en la respuesta | El administrador debe distinguir funciones deshabilitadas de acceso insuficiente. |
| Private vulnerability reporting | API explicitly returned `enabled: false` | Confirme la política con los mantenedores; MSRC es la ruta documentada para reportes. No habilite una vía de reporte competidora sin aprobación. |

## Problemas de documentación

El verificador de enlaces analizó **158 archivos Markdown en inglés**, encontrando **599 enlaces locales
y **601 destinos externos únicos** antes del nuevo informe.
Encontró 583 rutas locales existentes y 16 ocurrencias de rutas faltantes. Externos
resultados fueron 530 accesibles, 34 candidatos HTTP 404/410 confirmados con GET,
27 respuestas HTTP no verificadas, 9 fallos de red, y 1 URL de ejemplo/local omitida.
Un 404 autenticado o dependiente del contexto puede no indicar un recurso retirado.

<!-- audit:links -->

| Origen | Destino | Hallazgo |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Ruta faltante (4 ocurrencias) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Ruta faltante (2 ocurrencias) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Ruta faltante (2 ocurrencias) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Ruta faltante (4 ocurrencias) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Ruta faltante (2 ocurrencias) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Ruta faltante (2 ocurrencias) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; reemplazo NO VERIFICADO |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; reemplazo NO VERIFICADO |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; reemplazo NO VERIFICADO |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; reemplazo NO VERIFICADO |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; reemplazo NO VERIFICADO |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; reemplazo NO VERIFICADO |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; reemplazo NO VERIFICADO |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; reemplazo NO VERIFICADO |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; reemplazo NO VERIFICADO |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; reemplazo NO VERIFICADO |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; reemplazo NO VERIFICADO |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; reemplazo NO VERIFICADO |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; reemplazo NO VERIFICADO |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; reemplazo NO VERIFICADO |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; reemplazo NO VERIFICADO |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; reemplazo NO VERIFICADO |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; reemplazo NO VERIFICADO |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; reemplazo NO VERIFICADO |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; reemplazo NO VERIFICADO |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; reemplazo NO VERIFICADO |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; reemplazo NO VERIFICADO |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; reemplazo NO VERIFICADO |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; reemplazo NO VERIFICADO |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; reemplazo NO VERIFICADO |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; reemplazo NO VERIFICADO |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; reemplazo NO VERIFICADO |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; reemplazo NO VERIFICADO |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; reemplazo NO VERIFICADO |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; reemplazo NO VERIFICADO |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; reemplazo NO VERIFICADO |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; reemplazo NO VERIFICADO |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; reemplazo NO VERIFICADO |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; reemplazo NO VERIFICADO |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; reemplazo NO VERIFICADO |

<!-- /audit:links -->

Los enlaces HTML sin procesar, los anclajes de encabezado, las URL generadas dinámicamente y las URL dentro
ejemplos en bloques 'fenced' no fueron verificados exhaustivamente. La evidencia restringida conserva
todas las asignaciones URL/origen. No se adivinó ninguna URL de reemplazo únicamente para silenciar una
comprobación.

El README raíz y la guía de estudio ahora enlazan esta auditoría y distinguen las muestras heredadas
de las muestras de la disponibilidad actual del SDK. El registro de cambios documenta estas correcciones.
Los dos README de las calculadoras documentan su protocolo heredado real, las pruebas y
los requisitos de stderr. Otros fragmentos y la tabla completa del plan de estudios no han sido
reconciliados exhaustivamente con cada dependencia cambiada.

El PR #1279 eleva los README de TypeScript de first-server, client y LLM-client
a los mínimos de Node.js 20, coincidiendo con el adaptador Hono bloqueado en lugar de prometer
compatibilidad con Node.js 18. Todos los rangos de motor Node bloqueados en esos proyectos
aceptan 20.0.0; esto es una verificación de metadatos, no una ejecución en Node.js 20.

## Remediación prioritaria

| Prioridad | Acción | Módulo/rol propietario | Esfuerzo |
|---|---|---|---|
| Crítico | Revisar y fusionar los tres PRs con alcance, luego consultar las alertas nuevamente; no asumir el cierre automático | Mantenedores de los módulos 02, 03, 10 | M |
| Crítico | Resolver los grupos de asesoría restantes y validar cada ruta afectada; los bloqueadores están en el registro restringido | Mantenedores de los módulos 03, 04, 10 y de la muestra Rust | L |
| Alto | Clasificar en privado los candidatos a secretos y las alertas inaccesibles del escaneo de secretos; rotar solo cuando se identifique una credencial real | Responsable de seguridad del repositorio, propietarios de credenciales | M |
| Alto | Completar la revisión básica de seguridad de código fuente, escaneos del ecosistema nativo, comprobaciones HTTP, comprobaciones nube/base de datos y instalaciones limpias solo desde README | Todos los propietarios de muestras | L |
| Alto | Migrar muestras de SDK heredadas con pruebas de regresión a nivel de protocolo; preservar etiquetas explícitas de legado hasta verificar | Módulos 03, 04, 09, 10 | L |
| Medio | Reemplazar pruebas de marcador de posición fallidas y añadir pruebas de humos faltantes; completar evidencia de ejecución por muestra | Módulo 03 y laboratorios restantes | L |
| Medio | Conciliar tres alertas obsoletas con los gráficos de dependencias de la rama por defecto antes de cualquier descarte justificado | Administrador de seguridad del repositorio | S |
| Medio | Confirmar configuraciones de seguridad y añadir cobertura de actualizaciones de versión bajo revisión de los mantenedores | Administradores del repositorio | M |
| Bajo | Reparar enlaces locales confirmados y verificar reemplazos para candidatos externos con 404 | Módulos 02 a 12 y la navegación raíz | M |
| Bajo | Regenerar traducciones después de que se fusionen los cambios aprobados en la fuente en inglés | Responsables de la automatización de traducción | S |

## Decisiones humanas

- Asignar propietarios responsables a los grupos de alertas no resueltos y muestra incompleta
  ejecución; los roles de propietario en este informe no son asignaciones a personas nombradas.
- Decidir si conservar las lecciones heredadas o financiar migraciones de SDK totalmente validadas.
- Restaurar el acceso a artefactos parcheados no disponibles, o elegir reemplazos
  compatibles tras la revisión de compatibilidad. No omitir las verificaciones de certificados.
- Decidir sobre el descarte de alertas solo después de inspeccionar la aplicabilidad restringida
  de la evidencia; no se realizó ninguno aquí.
- Si algún candidato a secreto es genuino, rotarlo y decidir si es necesario reescribir el historial.
  No se intentó ninguna rotación de credenciales ni operación destructiva sobre el historial.
- Hacer que un administrador verifique la configuración del escáner inaccesible y decida si
  la desactivación de informes privados es intencional bajo la política MSRC.
- Proporcionar entornos de prueba en la nube/base de datos aprobados y credenciales a través de
  canales seguros para las validaciones en vivo restantes.

## Evidencia y veredicto

La sesión de auditoría conserva exportaciones de alertas con marcas temporales antes/después, errores de API,
metadatos de versiones oficiales, inventario y JSON de pines, registros de comandos npm,
`pip-audit` salidas, resultados exactos de verificación de solicitudes stdio, resultados de enlaces, y un
informe Gitleaks redactado. El complemento restringido hace referencia a estos artefactos
sin comprometer credenciales ni registros de seguridad autenticados sin procesar.

**Actual con la última especificación MCP: parcialmente. Todas las muestras funcionando:
no establecidas. Seguro: no establecido.** La línea base está actualizada y
los defectos específicos de enseñanza y de las calculadoras están corregidos, pero ocho servidores observados
siguen en un protocolo heredado y la cobertura sustancial de ejecución/seguridad
no está verificada. La última consulta en vivo aún tiene **185 alertas Dependabot abiertas:
21 críticas, 45 altas, 97 medias y 22 bajas**. Tres PRs trasladan recientemente 149 instancias de alerta originales
fuera de sus rangos reportados localmente; otras tres alertas en vivo
ya estaban claras en main auditado, y 33 siguen afectadas o sin remediar
localmente. Los recuentos de escaneo de secretos son desconocidos, no cero.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->