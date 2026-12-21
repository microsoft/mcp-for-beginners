<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Informe de remediación del currículo de MCP

## Veredicto y alcance

**Estado actualizado el 3 de diciembre de 2026, con respecto a `main` en
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Las solicitudes de incorporación de cambios de migración descritas a continuación
(#1277 a #1302) y las solicitudes de incorporación de cambios del recorrido para principiantes (#1318 a #1332) están
incorporadas en `main`; no había ninguna otra solicitud de incorporación de cambios abierta cuando se comprobó este estado. Los
ejemplos de primera parte tienen como objetivo MCP `2026-07-28`, con evidencia de ejecución nativa sin conexión para los
ámbitos indicados a continuación. Esto **no constituye una autorización de seguridad ni una certificación de todos los
SDK, implementaciones, integraciones externas ni fragmentos de documentación**.

La auditoría original comenzó en `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. La
revisión combinada de validación de fuentes es
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. La evidencia por módulo que figura a continuación se
registró con respecto a esas revisiones previas a la incorporación y es **histórica**; ; la evidencia
alojada actual está en [CI, cobertura de actualización y
reproducción](#ci-update-coverage-and-reproduction). Este informe reemplaza las
afirmaciones sobre el estado de la migración de la [auditoría histórica](AUDIT_REPORT.md); no
reescribe los resultados originales de esa auditoría.

Los módulos **00 a 12** están cubiertos. Los elementos generados `translations/` y
`translated_images/` no se editaron ni se contabilizaron como programas de primera parte.
Las exportaciones de seguridad autenticadas sin procesar, el registro completo de alertas, la evidencia de seguridad de fuentes
y los registros detallados de comandos permanecen en artefactos de sesión restringidos, no en
este repositorio público.

## Referencia oficial

Las fuentes oficiales de la/especificación de la versión se comprobaron el 2 y 3 de diciembre de 2026. El
historial completo de versiones de la especificación no contenía ninguna revisión estable más reciente ni
ninguna versión candidata (RC) más reciente. La versión anterior `2026-07-28-RC` no es la revisión final.

| Componente                            | Objetivo observado                                          | Evidencia oficial                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, final                                      | [Especificación][spec], [versión][spec-release], [registro de cambios][spec-changelog]                |
| SDK de Python                           | `mcp==2.3.0`                                             | [Versión][python-release]                                                                  |
| SDK de TypeScript                       | cliente modular/servidor/núcleo `2.4.0`; adaptador de Node `2.1.2` | [Versión][typescript-release]                                                              |
| Paquete monolítico heredado de TypeScript | `@modelcontextprotocol/sdk` versión `1.32.2`             | [Versión][legacy-typescript-release]; no es un SDK monolítico `2.4.0`                         |
| SDK de# C                               | `ModelContextProtocol` `2.4.0`                           | [Versión][csharp-release]                                                                  |
| SDK de Java / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| SDK de Rust                             | `rmcp` `3.12.1`                                          | [Versión][rust-release]                                                                    |
| Go                                   | No aplicable                                           | No hay código fuente de Go ni `go.mod` dentro del alcance                                                  |
| MCP Inspector                        | Versión oficial del código fuente `2.17.0`                         | [Versión][inspector-release]; ejecución del código fuente, no una instalación satisfactoria del artefacto de npm |
| Seguridad / autorización             | Revisión `2026-07-28`                                    | [Guía de seguridad][security-spec], [autorización][authorization-spec]                    |

Las cadenas de herramientas probadas fueron Node `26.14.0`, CPython `3.13.17`, SDK de .NET `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`y Rust `1.100.1`.
Estas son **versiones probadas**, y no evidencia de que funcione cada runtime mínimo declarado
Las herramientas y los entornos se aislaron; no se modificaron runtimes globales, credenciales,
configuración de seguridad ni validación de certificados.

## Instantánea histórica de alertas de seguridad y aplicabilidad local

> **Instantánea histórica, no el estado actual de las alertas.** Todo lo incluido en esta sección
> se recopiló el 3 de diciembre de 2026, aproximadamente entre las 02:00 y las 02:32 UTC, antes de que se
> incorporaran las solicitudes de migración. El estado actual de las alertas no se ha vuelto a consultar para este
> informe y no se afirma aquí. Los cambios incorporados no demuestran que se haya cerrado ninguna
> alerta de GitHub. Una persona mantenedora autorizada debe revisar la pestaña de Seguridad
> y volver a ejecutar las consultas paginadas (véase [tareas pendientes del
> operador](#documentation-and-remaining-operator-work)).

La recopilación final paginada de la API, realizada el **3 de diciembre de 2026, aproximadamente a las 02:00
UTC**, devolvió inicialmente los mismos **185 ID de registros** que la recopilación original. Se recopilaron todas las páginas. Es importante destacar que el endpoint consultado con
incluía
`state=open` un registro ya marcado como corregido el 23 de octubre **La**. consulta repetida e independiente confirmó esta discrepancia. Al contar los estados reales de los registros, se obtuvieron
184 alertas abiertas
y no 185. La exportación histórica se conserva **sin eliminar silenciosamente el registro corregido. Una consulta final a las**, 02:32 UTC
devolvió **182 registros abiertos más el registro que ya estaba corregido**
Las lecturas individuales directas de la **API confirmaron que los otros dos registros críticos obsoletos de la referencia pasaron a estar corregidos**. a las 02:28 UTC. No se atribuye ningún cierre a las solicitudes de migración, que todavía no se habían
incorporado en ese momento.
Severidad
Abiertas anteriormente

| Abiertas al final  | Recién fuera del intervalo original localmente | Obsoletas en la referencia y corregidas durante la auditoría | Aún dentro del intervalo original localmente | Crítica | Alta |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Media  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Baja      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Total    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Estas son       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **cantidades de instancias de alertas** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

no de avisos únicos ni de rutas de explotación **demostradas. La conciliación comparó el intervalo proporcionado para cada aviso con los archivos de bloqueo originales**, y confirmados para la integración:
las instancias conservan paquetes fuera de sus intervalos originales.
las instancias tienen paquetes ausentes de los árboles de dependencias regenerados.

- **75** las instancias corresponden a manifiestos de dependencias obsoletos incluidos en paquetes que se han eliminado.
- **98** registros que inicialmente estaban abiertos
- **9** ya estaban resueltos en la referencia y GitHub los
- **marcó como corregidos durante la instantánea.** registro corregido adicional
  también estaba resuelto en la referencia.
- **La ausencia no es un resultado de prueba: la evidencia del programa de reemplazo se registra** por separado. La comparación local de intervalos no es un nuevo análisis de todos los avisos, un descarte de alertas

ni un cierre de GitHub. Los recuentos de los avisos de la página de repositorio coincidían con los estados abiertos
reales correspondientes, no con los recuentos de filas devueltas sin filtrar.
Fuente o configuración
Resultado observado

| (instantánea)                  | Acción pendiente (Alertas abiertas de Dependabot)                   | descartadas                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| ; se devolvió un registro corregido adicional / Vuelve a ejecutar la consulta paginada y revisa los estados ahora que las solicitudes de incorporación se han integrado        | `182` / `0`Alertas de análisis de código abiertas | No deduzcas que la configuración del analizador está completa a partir de una lista vacía                  |
| Avisos del repositorio          | `0`                                          | No demuestra que no haya defectos no divulgados                            |
| Alertas de análisis de secretos              | `0`                                          | NO VERIFICADO                                               |
| HTTP             | **El administrador debe distinguir entre el acceso no disponible y el análisis desactivado**, Solicitudes de incorporación abiertas creadas por Dependabot `404`                   | Las solicitudes de remediación se prepararon manualmente; no son solicitudes del bot                  |
| Configuración predeterminada de CodeQL       | `0`                                          | NO VERIFICADO                                   |
| HTTP | **El administrador debe revisar la configuración efectiva**, Actualizaciones de seguridad `403`                   | configuración de alertas                                             |
| NO VERIFICADO / HTTP | **No se modificó ninguna configuración**, Informes privados `404`                   | La API devolvió                                                                  |
| Sigue                  | SECURITY.md `enabled: false`                | y MSRC; no habilites una alternativa sin aprobación [El](SECURITY.md) Registro de alertas de 185 filas |

privado conserva los 182 registros que estaban abiertos en **la instantánea y los tres registros corregidos que ya estaban obsoletos en la referencia. Incluye el** ID de origen,
GHSA/CVE, CVSS, paquete
ecosistema, manifiesto y líneas de referencia, muestra, intervalo afectado,/primera versión corregida, relación de dependencia, estado de la solicitud del bot, antigüedad en UTC,/versiones de referencia y actuales, estado de GitHub, grupo de corrección y disposición. Los datos de la API
que faltan se indican explícitamente como
NO VERIFICADO/Las tres entradas obsoletas de la referencia no se
atribuyen a estos cambios ni se descartaron. No se atribuye a este trabajo ningún cierre en tiempo real. **Grupos de remediación de dependencias**. Las ocho solicitudes de incorporación de cambios siguientes se integraron en
el 3 de diciembre de 2026.
Alcance

### Instancias originales recién atendidas

Solicitud de seguridad `main` Migración actual

| Módulo 02                     | Módulo 03, incluido Rust | Módulo 04     | Módulo 10 |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| La migración completa del módulo 04                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| reemplaza la actualización mínima de la dependencia heredada |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| ; ambas se integraron. Los recuentos de instancias corresponden a la conciliación del intervalo original                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| registrada en la instantánea anterior y no son un recuento actual de alertas.                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Seguimiento de migración y ejecución nativa (#1301) Todas las solicitudes de incorporación de esta tabla se integraron en
el 3 de diciembre de 2026 (#1282). La evidencia local
se registró en el código fuente de cada solicitud antes de su integración, no en

## ; la ejecución alojada posterior

el `main` (se describe en)CI, cobertura de actualización y
reproducción `main`PASS
significa que la comprobación local indicada se superó con el código fuente registrado. Los mocks del proveedor prueban la integración con el SDK, `main` pero no demuestran acceso real al proveedor. Las suites compartidas y las comprobaciones nativas superpuestas de [Inspector
no deben sumarse como si fueran recuentos independientes de aplicaciones.](#ci-update-coverage-and-reproduction). **Módulo** Acción y evidencia
Solicitud integrada
Límite explícito
Host/corregido
cliente

| roles de modelo, descubrimiento, MRTR, federación y afirmaciones de control de datos; cuatro referencias locales y lint de Markdown con alcance limitado superados | Tres diagramas revisados en el código fuente, no representados                                                                                                                                                                                                                   | Se reemplazaron API inventadas y obsoletas de cuatro lenguajes; compilación de C       | y Java, carga de Python y comprobación de sintaxis de JS superadas; 36 intercambios reales acotados por cable; comprobaciones finales de esquema JSON                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Los ejemplos integrados se probaron por separado; no se certificó la conformidad completa con las pruebas upstream/Lecciones actuales de seguridad OAuth y ejemplo protegido del SDK oficial; instalación limpia de npm/compilación, 21 pruebas, operación protegida de listado de Inspector por separado                                                                                           | [#1293][pr1293] | dos llamadas                                                                                  |
| 01     | Navegador/proveedor#/CIMD/la integración en la nube y la actualización final de avisos siguen sin verificarse/Se restauran las 14 raíces de npm; 13 compilaciones, además de sintaxis de JS, seis suites específicas y 14 comprobaciones centrales del protocolo; siete compilaciones de .NET                                                                                | [#1302][pr1302] | prueba de humo compartida; seis raíces de Java                                                    |
| 02     | 19 pruebas; seis grupos nativos de Rust; 46 comprobaciones de Python/Se produjo un tiempo de espera agotado al iniciar un proceso secundario de Python; la repetición completa sin cambios se superó; modelos en vivo/identidad/editor                                                                                      | [#1284][pr1284] | implementación no verificada/JS/TS: cuatro pruebas reales de protocolo; Python/cinco pruebas de paginación y ambos clientes documentados; prueba de humo HTTP de .NET independiente y administrada por Aspire; tres pruebas de Java y verificación limpia; ocho operaciones de Inspector                                          |
| 03     | Los datos de finalización son explícitamente simulados; la implementación en la nube y la actualización final de la auditoría de npm no están verificadas/Se reemplazaron los canales secundarios heredados por flujos explícitos actuales, llamadas controladas por el proveedor y ejemplos ejecutables; 31 comprobaciones de Python, cuatro pruebas de Java, comprobaciones sin conexión del notebook y cinco operaciones de Inspector/Azure en vivo                              | [#1289][pr1289] | Foundry/búsqueda/intermediarios/calidad y análisis de NVD no verificados |
| 04     | Se reemplazaron las API inventadas de contribución de la biblioteca estándar/por un servidor CSV real y acotado; seis pruebas, cliente documentado y llamada de listado y filtrado de Inspector superada/Sin acceso a URL                                | [#1301][pr1301] | ni archivos; publicación y otras plataformas no verificadas.                              |
| 05     | 75                                      | [#1285][pr1285] | 98/9/2 registros inicialmente abiertos/1 registro corregido adicional/2                                                             |
| 06     | 3/4/5                                                                                   | [#1296][pr1296] | 6/7                                                                 |
| 07     | Se reemplazaron las API no compatibles/estadísticas/afirmaciones de cumplimiento con tres escenarios sintéticos basados en el código fuente; nueve pruebas, lista de clientes e Inspector/pérdida decimal pasó                                                                  | [#1298][pr1298] | Sin validez clínica ni EHR en producción/finanzas/compatibilidad con las revisiones de reclamaciones de proveedores en servidores externos no verificada                          |
| 08     | Se reemplazó el pseudocódigo incompleto por la búsqueda actual de documentos y el flujo de trabajo del cliente; siete pruebas nuevas, seis pruebas conservadas del sidecar SQLite y lista de Inspector/la prueba de búsqueda pasó                                                               | [#1297][pr1297] | El sidecar es un auxiliar de Python ordinario, no un endpoint MCP                                                                     |
| 09     | Se eliminó Chainlit/Semantic Kernel `mcp<2` bloqueo; el valor predeterminado actual es HTTP sobre stdio local y la CLI de planes de estudio acotados; pasan 11 comprobaciones de unittest, la compilación y los comandos documentados/El endpoint público Learn rechazó la detección moderna; la interoperabilidad heredada explícita opcional es independiente                                                           | [#1286][pr1286] | Se unificaron los laboratorios del SDK actual y se eliminaron los árboles antiguos de Inspector incluidos; 17 pruebas en entornos pip con hash bloqueado y uv congelado; listeners reales, Chromium, Git temporal y lanzamiento del editor capturado; pruebas de CLI y demostración de la GUI real de Inspector                        |
| 10     | Inferencia en vivo, Toolkit autenticado | [#1290][pr1290] | La interfaz de Copilot, el clon externo y la GUI real del editor no están verificados/Se agregó una base de datos canónica                             |
| 11     | aplicación RAG para las 13 lecciones; pasan 39 pruebas, una omisión por base de datos en vivo; regresión de detección real y comprobaciones de herramientas de Inspector/PostgreSQL en vivo                                                                                 | [#1283][pr1283] | RLS, identidad, embeddings, implementación y carga no verificados/Se corrigieron la configuración de herramientas y la compatibilidad                                                     |
| 12     | límites de seguridad; destinos locales y externos pasan; también pasan la calculadora existente y las comprobaciones modernas en bruto/IU actual de la aplicación                                                                                   | [#1288][pr1288] | OAuth/los pasos de la nube no se ejecutaron/El inventario actual restringido complementa las 77 raíces candidatas originales                                                                                 |

con nuevas suites compartidas y ejemplos de reemplazo. Registra
las dependencias declaradas por separado de los entornos de ejecución probados y del comportamiento observado en el protocolo
. Las lecciones documentales, las raíces agregadas, los cuadernos, los auxiliares, los clientes y los paquetes de lanzamiento
eliminados no se presentan como servidores que se ejecutan de forma independiente.
Se conservan las declaraciones del SDK actual y los archivos de bloqueo para que los resultados nativos registrados sean reproducibles,
no como garantías de compatibilidad permanentes. Se eliminó la
antigua restricción del valor predeterminado del módulo 09. Ninguna declaración conservada
impide una corrección de los rangos de alertas originales; esa conclusión no sustituye `mcp<2` los análisis de avisos nuevos bloqueados. El inventario privado de decisiones sobre versiones fijadas
distingue las declaraciones reales del SDK de las coincidencias de búsqueda amplia con nombres o
propiedades de proyectos.
Cambios en el protocolo y las directrices de seguridad
Requisito

## Implementado o probado

| Límite             | Núcleo sin estado                                                                                                             | Detección real; solicitud                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| , identidad del servidor, resultados completos; sin negociación heredada          | encabezado de sesión en las rutas modernas probadas `_meta`No es una suite exhaustiva de conformidad con el SDK original/Transporte        | Clientes nativos stdio y Streamable HTTP                                                            |
| servidores; enrutamiento HTTP moderno               | comprobaciones de resultados/El proxy de producción, el navegador, la implementación y las políticas de origen requieren validación específica del entorno/MRTR                                                  | Resolución real de entradas a cargo del cliente              |
| integración del proveedor, respuestas tipadas y estado protegido en los ejemplos aplicables                    | La integridad no equivale a consumo de un solo uso ni a idempotencia de efectos; la repetición autorizada exacta puede repetir un efecto/Evidencia de detección                 | Los clientes de Python envían explícitamente la detección, validan |
| y luego la adoptan      | El modo forzado `DiscoverResult`por sí solo puede devolver datos sintéticos en caché y no constituye evidencia del protocolo                                                   | Comportamiento de la caché `discover()` Las comprobaciones en bruto cubren                       |
| , los campos de caché, la identidad del servidor, el listado determinista y las entradas inválidas/y ausentes en suites identificadas   | La normalización de Inspector no constituye evidencia para todos los campos en bruto `resultType`Paginación/Catálogo inmutable de 12 recursos, páginas de cuatro elementos, validación del cursor, entradas legibles y errores de cursor obsoleto       | inválido                                                 |
| No se afirma que haya semántica de instantáneas de producción con varios escritores              | Funciones obsoletas/Muestreo                  | Raíces                                                      |
| Distinciones de registro, reemplazos actuales, suscripciones opcionales     | etiquetado de progreso y de la extensión Tasks/No se afirma que se haya implementado o probado cada extensión opcional/OAuth y autorización/Responsabilidades del servidor de recursos frente a las del cliente                | del proveedor, audiencia                                            |
| emisor | comprobaciones de ámbito, sin transferencia directa de tokens, CIMD/PKCE/directrices de SSRF/La integración interactiva con el emisor y los controles de producción para varios inquilinos no están verificados/Confianza y efectos secundarios/Autorización vinculada al solicitante, entradas acotadas, mínimo privilegio, contenido de herramientas no confiable y directrices de conciliación | No se afirma en general que los identificadores, las anotaciones o los filtros de contenido apliquen la autorización                              |
| Una búsqueda de patrones obsoletos en el código fuente rastreado produjo  | coincidencias, clasificadas en lugar de                      | eliminadas a ciegas: cuatro llamadas válidas a C                         |

stdio-builder, seis aserciones de que **19** no hay encabezados de sesión, una aserción integrada del método de muestreo MRTR, una inicialización del generador de claves
RSA y siete usos de# la clase del SDK en las pruebas. Estos no demuestran el comportamiento del protocolo heredado. Las comparaciones históricas,
los modos explícitos de compatibilidad externa, los alias de CLI y las explicaciones de funciones
obsoletas se etiquetan intencionalmente como tales./Una revisión estática independiente y específica de los límites de confianza de producción modificados `ClientSession`
no encontró
vulnerabilidades nuevas de alta confianza en el código fuente dentro del
alcance revisado

No fue una evaluación de seguridad integral de línea base, en tiempo de ejecución, de dependencias, de implementación ni formal. La
evidencia restringida conserva las limitaciones de casos límite del SDK; no **se publicó ningún hallazgo sensible como aviso público.
Evidencia y lagunas de los analizadores**. Comprobación
Evidencia actual
Salvedad

## Rangos de alertas originales de GitHub

| Los 185 ID originales conciliados en la instantánea del 3 de diciembre: 182 abiertos y tres corregidos, obsoletos desde la línea base; 182 quedaron sin alertas localmente                           | Histórico, no estado actual de las alertas; no cubre avisos nuevos ni se atribuye a este trabajo ningún cierre en vivo                                                                                                              | Auditorías de npm                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Varias auditorías con alcance definido pasaron; varias actualizaciones finales devolvieron HTTP    | ; se conservaron los fallos TLS de los endpoints directos       | NO VERIFICADO         |
| cuando falló; los grafos anteriores centrados únicamente en seguridad no son resultados de auditoría de la migración moderna                      | NuGet `429`Doce análisis de proyectos no informaron vulnerabilidades conocidas en las comprobaciones de los propietarios compilados            | **No demuestra la seguridad de todas las aplicaciones** Cargo             |
| Seis auditorías nativas pasaron tras la corrección; se conservaron las advertencias informativas de mantenimiento                           | Las coincidencias con avisos y el número de instancias de alertas de GitHub son medidas distintas                                           | Java dependency-check                                                                        |
| La base de datos NVD                           | acceso a la API incompleto                                       | NO VERIFICADO                                     |
| no es un análisis limpio           | Python/Se conserva la evidencia de auditoría nativa anterior; los nuevos entornos con versiones fijadas se restauran y pasan                                                                                            | **La coherencia de dependencias no es un análisis de vulnerabilidades; los resultados anteriores no certifican todos los entornos finales**, Compilación opcional del código fuente de Inspector                                                                             |
| Las anulaciones explícitas del módulo 10: las auditorías de root, web y launcher devolvieron cero; falló la actualización independiente del subproyecto CLI                          | TLS `pip check`                                  | La versión del código fuente, la publicación en npm, la CLI, la GUI y la auditoría del árbol completo son afirmaciones independientes |
| CodeQL | Las comprobaciones de PR del módulo 03 pasaron los análisis de cinco lenguajes; la `429`/ejecución en | pasó los seis                           |
| añade Actions                          | Las ejecuciones observadas no demuestran la configuración de todo el repositorio; la configuración de default-setup está [`main` NO VERIFICADA `5fea3b7`][main-codeql] Secretos (El análisis final redactado del árbol de trabajo encontró un JWT de laboratorio sin cambios y vencido; no se confirmó ninguna credencial activa; la API no estaba accesible)   | No es una comprobación de validez de credenciales activas ni un análisis completo del historial; no se rotaron credenciales ni se reescribió el historial **Las comprobaciones de la CLI de Inspector usaron el commit oficial del código fuente**       |
| . La ejecución de la versión                         | se estableció a partir de ese código fuente. No se pudo verificar la paridad con la publicación de npm.         | El módulo 10 documenta anulaciones reproducibles y específicas para herramientas opcionales, así como pruebas independientes de la                      |

GUI; esos resultados no certifican el árbol de CLI intacto usado en otros lugares.
`2069a1a4d8c777360621f4c90c04017012bd5fae`CI, cobertura de actualizaciones y reproducción `2.17.0` El PR
añadió validación nativa con filtros por ruta, detección de manifiestos,
dependencias de suites compartidas y cobertura de Dependabot. Se fusionó en
Evidencia actual alojada en

## En el

[commit #1281][pr1281] , que incluye todos los
PR de migración y de recorrido para principiantes:
`main`.

### El `main`

Ejecución de validación de ejemplo `main` evento push; `5fea3b7f8d0919dd089a52c916daa0c89d44602c`definición del flujo de trabajo
correcta: pasaron 29 de 29 trabajos

- superados [Estos incluyen el trabajo de selección más][main-ci] (28 unidades de ejecución nativas [6 Cargo, 8 Maven, 3 npm, 2 NuGet y 9 pip
  . Ninguno se omitió.](.github/workflows/samples-ci.yml)) **La
  ejecución de CodeQL**. pasó los seis **análisis: Rust,**
  (Actions, Python, JavaScript)TypeScript, Java
- Kotlin y C [. GitHub indicó que el evento era][main-codeql] ; la configuración efectiva de default-setup sigue **NO VERIFICADA** consulta
  la tabla de configuración/Una nueva ejecución local en el mismo commit pasó/regresiones de infraestructura#la instantánea anterior que figura abajo registraba 49
  . El informe de selección completo volvió a `dynamic`detectar
  **entradas de directorio** (de ecosistemas que cubren [manifiestos y archivos de bloqueo rastreados](#historical-security-alert-snapshot-and-local-applicability)).
- unidades ejecutables y **50** miembros cubiertos
  (por una suite compartida.)Los PR posteriores del recorrido para principiantes son en su mayoría documentación, pero cuatro de ellos
  1329 y **71** también modificaron cuadernos, código o pruebas, y el/PR **99** 1332 modificó el registro de ejemplos. Estos cambios son posteriores a la evidencia del
  rastreador de módulos anterior a la fusión; la ejecución alojada satisfactoria en **28** los cubre. **43** Esa ejecución no demuestra el acceso a proveedores en vivo, el comportamiento de herramientas gráficas o
  tecnologías de asistencia, la privacidad de archivos de tokens de Windows ni todos los ejemplos

de documentación en línea.
(#1323, #1325, #Los módulos 00, 01 y 12 no tienen unidades de ejecución alojadas; su evidencia consiste en las #1332) comprobaciones locales y en línea anteriores registradas arriba, no en la matriz alojada.
Evidencia histórica anterior a la fusión #En la instantánea de código fuente integrado anterior,
las clasificaciones explícitas de las candidatas de auditoría originales se conservan. `main` entradas de directorio
de ecosistemas detectadas abarcan
manifiestos
y archivos de bloqueo rastreados.
unidades de ejecución nativas se ocupan de sí mismas y de los
miembros de suites compartidas; ninguna de esas 71 entradas se descarta sin indicarlo.

### regresiones de infraestructura pasaron, incluida la cobertura real del YAML de Dependabot,

del cliente independiente, (`a76d99d1…`):

- **77** la paginación,
- **71** el enrutamiento de auxiliares y las rutas de soluciones rastreadas./El inventario estático regenerado encontró **99** declaraciones de dependencias y
  archivos Python
- **28** analizados. El análisis sintáctico no equivale a ejecutar el programa. **43** Los recuentos usan denominadores distintos y explícitos. Una suite compartida no se repite
  por cada proyecto de producción. El flujo de trabajo no ejecuta todos los ejemplos de Markdown
- **49** en línea; no se debe presentar la evidencia independiente en cuatro lenguajes del módulo 01 como
  cobertura de la matriz alojada./Los argumentos exactos de instalación,/compilación
  y prueba de cada unidad se mantienen en
- el registro de ejemplos **72** y se explican en
  la documentación del ejecutor **96** . Los comandos faltantes, las salidas distintas de cero

y el descubrimiento de pruebas vacío provocan un fallo, no una omisión.
El comando anterior crea un informe de selección local; no se deben confirmar registros generados
ni exportaciones autenticadas. La compilación de sintaxis de Python no es una compilación del paquete,
y un selector satisfactorio no equivale a una matriz de aplicaciones satisfactoria.

La/primera ejecución de integración/falló por una ruta de solución incorrecta del módulo 04
[y por la ausencia de los 10 manifiestos anteriores del módulo 08.](../../.github/samples.json) Estos últimos los aportaron sus migraciones. Una segunda ejecución confirmó el defecto de la ruta de solución. Se
[corrigió en el PR](.github/scripts/README.md)1281, con una regresión que falla si no se aplica la corrección. La
segunda ejecución pasó sus otros 28 trabajos, incluidos los 10 reemplazos del módulo 08.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

La
ejecución combinada corregida del código fuente
validó la revisión anterior a la fusión

CORRECTO, pasaron 29 de 29 trabajos [Estos incluían el trabajo de detección][initial-ci] y de infraestructura, además de las
28 unidades de ejecución nativas/Ningún trabajo estaba
pendiente, cancelado, fallido ni omitido cuando se leyó el resultado final. Siguen aplicándose las omisiones de casos de prueba documentadas,
como el caso de base de datos en vivo; los trabajos satisfactorios no #demuestran cobertura de integración en vivo ni todos los ejemplos de documentación en línea.
Historial de integración/Los PR de los módulos se prepararon como pilas nativas y PR independientes, y luego se fusionaron
en [el 3 de diciembre de 2026. Se conserva el orden de revisión anterior como][final-ci] referencia:
`a76d99d1…`: **Pila nativa**. y luego
Pila nativa **, y luego**. La suite .NET del módulo 04 usa el auxiliar del módulo 03.
Pila nativa
y luego
Los PR de los módulos restantes eran independientes. Las actualizaciones del documento histórico raíz están en

### ; este informe y la infraestructura de CI están en

Base de la pila
orden `main` cabecera
Las comprobaciones de las protecciones de cola se realizaron antes del registro y las

- condiciones posteriores exactas se verificaron después. El registro de la pila no **1287**: [#1278][pr1278] fusionó [#1284][pr1284].
- por sí mismo los PR, habilitó la fusión automática, descartó alertas, rebasó las ramas de otros propietarios ni cambió **1299**: [#1279][pr1279], [#1289][pr1289]nada más. [#1301][pr1301];
  y
- con **1300**: [#1277][pr1277] Los [#1290][pr1290].
- En
  La [#1280][pr1280]De
  [#1281][pr1281].

la/las/el/los
para **a** se
ni
de configuración. Las fusiones posteriores constan en el historial de PR.

## Documentación y tareas restantes para los operadores

Las referencias locales originalmente confirmadas como faltantes y los destinos retirados se
repararon o eliminaron mediante las PR de sus módulos correspondientes. Se
comprobaron los enlaces de reemplazo; no se hicieron conjeturas. Los destinos/condicionales con acceso restringido siguen
explícitamente sin verificar. La evidencia de lint de alcance limitado no significa que todo el repositorio esté limpio: se
declaran los hallazgos de formato conservados, en particular las líneas largas de los módulos 01/02/a 04 y
parte del material avanzado, en las PR individuales. Una comprobación completa de los enlaces Markdown antes de la fusión resolvió
818 referencias locales **en** documentos **174
De los**. 449 destinos externos, **se obtuvo una respuesta satisfactoria; ocho siguen**, **441** sin verificar debido a respuestas condicionales
denegadas, tiempos de espera de la red o dos/páginas de navegación social de GitHub que devuelven HTTP 404 a usuarios anónimos. No se certificaron los anclajes, el HTML sin procesar,
las URL en tiempo de ejecución ni el comportamiento de la interfaz con sesión iniciada. Una comprobación local independiente
de los documentos en inglés en esta actualización
(fuera de (y `translations/` )
`translated_images/`) encontró **1.520 referencias a archivos locales** en **175 documentos**
y ningún destino realmente faltante; el único elemento señalado es un falso positivo de bloque de código
en `03-GettingStarted/10-advanced/README.md`. Se utilizó un método de recuento distinto al de las cifras históricas anteriores, por lo que los dos conjuntos no son
comparables, y no se volvieron a comprobar los enlaces externos, que siguen
SIN VERIFICAR **en el estado fusionado.**
Cada archivo fuente Markdown en inglés modificado requiere una nueva traducción después de la revisión. Cada

PR de módulo y de la ruta para principiantes enumera sus rutas de origen exactas; el
final restringido
proporciona la unión para las PR de migración. Esta `retranslation-paths.json` actualización también modifica
y `README.md`, `changelog.md` . No edites a mano las traducciones generadas. En el `REMEDIATION_REPORT.md`.
commit `main` , ningún commit `5fea3b7`ha afectado
desde el 2 de diciembre de 2026, por lo que las copias traducidas van a la zaga `translations/` de los cambios fusionados en inglés. Solo
se registra en `samples-ci.yml` ; el flujo de trabajo de traducción que
`.github/workflows/`hace referencia a `AGENTS.md` no está presente en esta copia de trabajo. Los responsables de mantenimiento deben confirmar el proceso mantenido de
Co-op Translator en lugar de suponer que se ejecutó la regeneración.
Las acciones pendientes requieren un responsable de mantenimiento autorizado o un entorno aprobado:

Ahora que las PR están fusionadas, vuelve a ejecutar todas las exportaciones paginadas de alertas y los análisis nativos recientes de avisos de seguridad,

1. y compáralos con la instantánea histórica anterior.
   No consideres que los parches fusionados cierran las alertas. Reconcilia los tres
   registros obsoletos de la línea de base antes de descartar ninguna alerta.
   Confirma el análisis de secretos, la protección contra inserciones, la configuración de actualizaciones de seguridad y
2. la cobertura efectiva de CodeQL. Sigue las pautas de MSRC para los informes sensibles.
   Completa las comprobaciones en vivo de emisor
3. PKCE/CIMD, base de datos/RLS, modelo, nube/proxy, interfaz de usuario y/comprobaciones de implementación con recursos y credenciales aprobados. No consideres que las simulaciones
   ni los entornos de loopback son esas integraciones.
   Inspecciona las limitaciones de los SDK anteriores y la evidencia bloqueada del escáner, y verifica el
4. conjunto completo de pruebas de conformidad antes de afirmar que existe conformidad total.
   Vuelve a generar las traducciones mediante el proceso mantenido y confirma que se
5. ejecutó, porque los cambios fusionados en inglés aún no están reflejados.
   En resumen

**los cambios de migración y de la ruta para principiantes se fusionaron en:** . En
`main`, la validación alojada de Sample tuvo `5fea3b7`29 de 29 trabajos (y las seis de seis ejecuciones de análisis de CodeQL se completaron correctamente; los ejemplos didácticos de primera parte cuentan con reemplazos sin conexión actuales y funcionales, y las brechas restantes están documentadas. El estado actual de la pestaña Seguridad) no se volvió a consultar para este informe: las 182 alertas abiertas
(de la instantánea histórica son anteriores a las fusiones y no representan un recuento actual.) La certificación completa de implementación, análisis y protocolos
no está establecida
.
.
. **.**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->