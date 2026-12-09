<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Informe de remediación del currículo de MCP

## Veredicto y alcance

**Estado actualizado el 3 de diciembre de 2026, frente a `main` en
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Las PR de migración descritas a continuación
(#1277 a #1302) y las PR de la ruta para principiantes (#1318 a #1332) se
fusionaron en `main`; no había otras PR abiertas cuando se comprobó este estado. Los
ejemplos de primera parte tienen como objetivo MCP `2026-07-28`, con pruebas nativas de ejecución sin conexión para los
alcances que se indican a continuación. Esto **no es una autorización de seguridad ni una certificación de cada
SDK, implementación, integración externa o fragmento de documentación.**.

La auditoría original comenzó en `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. La
revisión combinada de validación de fuentes es
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Las pruebas por módulo que se indican a continuación se
registraron con esas revisiones previas a la fusión y son **históricas**; ; la
evidencia alojada actual está en [CI, cobertura de actualizaciones y
reproducibilidad](#ci-update-coverage-and-reproduction). Este informe reemplaza las
afirmaciones sobre el estado de la migración de la [auditoría histórica](AUDIT_REPORT.md); no
reescribe los resultados originales de esa auditoría.

Los módulos **00 a 12** están cubiertos. Los archivos generados `translations/` y
`translated_images/` no se editaron ni se contabilizaron como programas de primera parte.
Las exportaciones de seguridad autenticadas sin procesar, el registro completo de alertas, las pruebas de seguridad del código fuente
y los registros detallados de comandos permanecen en artefactos de sesión restringidos, no en
este repositorio público.

## Base oficial

Las fuentes de la especificación de/versión oficial se comprobaron el 2 y 3 de diciembre de 2026. El
historial completo de versiones de la especificación no contenía ninguna revisión estable más reciente ni
ningún RC más reciente. La `2026-07-28-RC` versión anterior no es la revisión final.

| Componente                            | Objetivo observado                                          | Pruebas oficiales                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, final                                      | [Especificación][spec], [versión][spec-release], [registro de cambios][spec-changelog]                |
| SDK de Python                           | `mcp==2.3.0`                                             | [Versión][python-release]                                                                  |
| SDK de TypeScript                       | cliente modular/servidor/núcleo `2.4.0`; adaptador de Node `2.1.2` | [Versión][typescript-release]                                                              |
| Paquete monolítico heredado de TypeScript | `@modelcontextprotocol/sdk` versión `1.32.2`             | [Versión][legacy-typescript-release]; no es un SDK monolítico `2.4.0`                         |
| SDK de# C#                               | `ModelContextProtocol` `2.4.0`                           | [Versión][csharp-release]                                                                  |
| SDK de Java / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| SDK de Rust                             | `rmcp` `3.12.1`                                          | [Versión][rust-release]                                                                    |
| Go                                   | No aplicable                                           | No hay código fuente de Go ni `go.mod` dentro del alcance                                                  |
| MCP Inspector                        | Versión oficial del código fuente `2.17.0`                         | [Versión][inspector-release]; ejecución del código fuente, no una instalación correcta del artefacto npm |
| Seguridad / autorización             | Revisión `2026-07-28`                                    | [Guía de seguridad][security-spec], [autorización][authorization-spec]                    |

Las cadenas de herramientas probadas fueron Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`y Rust `1.100.1`.
Estas son **versiones probadas**, no pruebas de que todos los runtimes mínimos declarados
funcionen. Las herramientas y los entornos se aislaron; no se modificaron runtimes globales, credenciales,
configuraciones de seguridad ni validaciones de certificados.

## Instantánea histórica de alertas de seguridad y aplicabilidad local

> **Instantánea histórica, no el estado actual de las alertas.** Todo lo incluido en esta sección
> se recopiló el 3 de diciembre de 2026, aproximadamente entre las 02:00 y las 02:32 UTC, antes de que se
> fusionaran las PR de migración. El estado actual de las alertas no se ha vuelto a consultar para este
> informe y aquí no se afirma nada al respecto. Los cambios fusionados no demuestran que ninguna
> alerta de GitHub esté cerrada. Un mantenedor autorizado debe inspeccionar la pestaña Seguridad
> y volver a ejecutar las consultas paginadas ((véase [trabajo restante del operador
> ).](#documentation-and-remaining-operator-work)).

La recopilación final de la API paginada del **3 de diciembre de 2026, aproximadamente a las 02:00
UTC**, devolvió inicialmente los mismos **185 ID de registros** que la
recopilación original. Se recopilaron todas las páginas. Es importante destacar que el endpoint consultado con
`state=open` incluyó **un registro ya marcado como corregido el 23 de octubre**. . Una
consulta repetida independiente confirmó esta discrepancia. El recuento de los estados reales de los registros arrojó
lo siguiente: **184 alertas abiertas**, , no 185. La exportación histórica se conserva
sin eliminar silenciosamente el registro corregido. Una consulta final a las **02:32 UTC**
devolvió **182 registros abiertos más ese registro ya corregido**. . Las lecturas individuales directas de la
API confirmaron que los otros dos registros críticos obsoletos de la línea base se corrigieron
a las 02:28 UTC. No se atribuye ningún cierre a las PR de migración, que aún no se habían
fusionado en ese momento.

| Gravedad  | Abiertas antes | Abiertas al final | Ahora fuera del rango original a nivel local | Corregidas durante la auditoría, obsoletas en la línea base | Aún dentro del rango original a nivel local |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Crítica  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Alta      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Media    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Baja       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Total** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Estas son **cantidades de instancias de alertas**, no avisos únicos ni rutas de explotación demostradas
La conciliación comparó el rango proporcionado para cada aviso con los archivos de bloqueo originales
y de integración confirmados en el repositorio:

- **75** instancias tienen paquetes retenidos fuera de sus rangos originales.
- **98** instancias tienen paquetes ausentes de los árboles de dependencias regenerados.
- **9** instancias corresponden a manifiestos de dependencias obsoletos incluidos en paquetes que se han eliminado.
- **2 registros inicialmente abiertos** ya estaban resueltos en la línea base y fueron
  marcados como corregidos por GitHub durante la instantánea.
- **1 registro corregido adicional** también ya estaba resuelto en la línea base.

La ausencia no es un resultado de pruebas: las pruebas del programa de reemplazo se registran
por separado. Una comparación local de rangos no equivale a un nuevo análisis de todos los avisos, al cierre de una alerta
ni a un cierre en GitHub. Los recuentos de los avisos de inserción coincidían con los respectivos
estados abiertos reales, no con los recuentos de filas devueltas sin filtrar.

| Fuente o configuración                  | Resultado observado ((instantánea))                   | Acción pendiente                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Dependabot abiertas / descartadas        | `182` / `0`; se devolvió un registro corregido adicional | Volver a ejecutar la consulta paginada e inspeccionar los estados ahora que las PR están fusionadas                  |
| Alertas abiertas de análisis de código          | `0`                                          | No deducir la configuración completa del escáner a partir de una lista vacía                            |
| Avisos del repositorio              | `0`                                          | No es prueba de que no haya defectos no divulgados                                               |
| Alertas de análisis de secretos             | **SIN VERIFICAR**, HTTP `404`                   | El administrador debe distinguir entre acceso no disponible y análisis desactivado                  |
| PR abiertas creadas por Dependabot       | `0`                                          | Las PR de remediación se prepararon manualmente; no son PR de bots                                   |
| Configuración de la configuración predeterminada de CodeQL | **SIN VERIFICAR**, HTTP `403`                   | El administrador debe inspeccionar la configuración efectiva                                             |
| Actualizaciones de seguridad / configuración de alertas | **SIN VERIFICAR**, HTTP `404`                   | No se modificó ninguna configuración                                                                  |
| Notificación privada                  | La API devolvió `enabled: false`                | Siga [SECURITY.md](SECURITY.md) y MSRC; no habilite una alternativa sin aprobación |

El **Registro de alertas de 185 filas** privado conserva los 182 registros que estaban abiertos en
la instantánea y los tres registros corregidos que seguían obsoletos en la línea base. Incluye el/ID de origen,
GHSA/CVE, CVSS, paquete/ecosistema, líneas de manifiesto y línea base, muestra,
intervalo afectado, primera versión corregida, relación de dependencia, estado del PR del bot, antigüedad en UTC,
versiones de la línea base/actuales, estado en GitHub, grupo de corrección y resolución. Los datos que faltan en la API
se indican explícitamente como **NO VERIFICADOS**. Las tres entradas obsoletas en la línea base no se
atribuyen a estos cambios y no se descartaron. No se atribuye ningún cierre en el entorno activo a
este trabajo.

### Grupos de corrección de dependencias

Los ocho PR siguientes se fusionaron en `main` el 3 de diciembre de 2026.

| Ámbito                     | Instancias originales abordadas por primera vez | PR de seguridad     | Migración actual |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Módulo 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Módulo 03, incluido Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Módulo 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Módulo 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

La migración completa del módulo 04 (#1301) sustituye la actualización mínima de la dependencia heredada
(#1282) (#1282); ambos se fusionaron. Los recuentos de instancias corresponden a la conciliación de los intervalos originales
registrada en la instantánea anterior y no son un recuento actual de alertas.

## Seguimiento de migración y ejecución nativa

Todos los PR de esta tabla se fusionaron en `main` (3 de diciembre de 2026). La evidencia local
se registró en el código fuente de cada PR antes de la fusión, no en `main`; la ejecución posterior
alojada en `main` se describe en [CI, cobertura de actualizaciones y
reproducción](#ci-update-coverage-and-reproduction). **APROBADO** significa que la comprobación local
indicada se superó en el código fuente registrado. Los simuladores de proveedores ejercitan la integración
del SDK sin demostrar el acceso real a los proveedores. Las suites compartidas y las comprobaciones
nativas/de Inspector que se solapan no deben sumarse como recuentos independientes de
aplicaciones.

| Módulo | Acción y evidencia                                                                                                                                                                                                                   | PR fusionado       | Límite explícito                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Corregidas las afirmaciones sobre roles de host/cliente/modelo, descubrimiento, MRTR, federación y control de datos; cuatro referencias locales y lint de Markdown delimitado superados                                                                                           | [#1293][pr1293] | Tres diagramas revisados en el código fuente, sin renderizar                                                                                  |
| 01     | Sustituidas las API inventadas/obsoletas de cuatro lenguajes; compilación de C#/Java, carga de Python/JS/sintaxis superadas; 36 intercambios reales acotados por conexión; comprobaciones finales del esquema JSON                                                                                | [#1302][pr1302] | Ejemplos en línea probados por separado; no se certifica la conformidad completa con el proyecto original                                                    |
| 02     | Lecciones actuales sobre OAuth/seguridad y ejemplo protegido del SDK oficial; instalación limpia de npm/compilación, 21 pruebas, lista separada de Inspector protegido/dos llamadas                                                                                      | [#1284][pr1284] | La integración del navegador/proveedor/CIMD/nube y la actualización final de avisos siguen sin verificarse                                          |
| 03     | Se restauran las 14 raíces de npm; 13 compilaciones más sintaxis JS, seis suites específicas y 14 comprobaciones centrales del protocolo; siete compilaciones de .NET/prueba básica compartida; seis raíces Java/19 pruebas; seis grupos nativos de Rust; 46 comprobaciones de Python                              | [#1289][pr1289] | Se produjo un tiempo de espera en el arranque de un proceso hijo de Python; la repetición completa sin cambios se superó; modelos reales/identidad/editor/despliegue sin verificar |
| 04     | JS/TS: cuatro pruebas reales del protocolo; Python/paginación: cinco pruebas y ambos clientes documentados; prueba básica de HTTP autónomo y gestionado por Aspire en .NET; tres pruebas de Java y verificación limpia; ocho operaciones de Inspector                                | [#1301][pr1301] | Los datos de finalización son explícitamente simulados; despliegue en la nube y actualización final de npm-audit sin verificar                              |
| 05     | Sustituidos los canales secundarios heredados por flujos actuales explícitos, llamadas gestionadas por el proveedor y ejemplos ejecutables; 31 comprobaciones de Python, cuatro pruebas de Java, comprobaciones de notebooks sin conexión y cinco operaciones de Inspector                                      | [#1285][pr1285] | Azure/Foundry/búsqueda/intermediarios/calidad y análisis de NVD en entornos reales sin verificar                                                             |
| 06     | Sustituidas las API inventadas de contribución/de la biblioteca estándar por un servidor CSV real acotado; seis pruebas, cliente documentado y lista de Inspector/llamada de filtrado superados                                                                                   | [#1296][pr1296] | Sin acceso a URL/archivos; publicación y otras plataformas sin verificar                                                                 |
| 07     | Sustituidas las API no compatibles/estadísticas/afirmaciones de cumplimiento por tres escenarios sintéticos fundamentados en fuentes; nueve pruebas, cliente y lista de Inspector/llamada de pérdida decimal superados                                                                  | [#1298][pr1298] | No se afirma validez clínica ni conexión real con EHR/finanzas/proveedores; compatibilidad con revisiones del servidor externo sin verificar                          |
| 08     | Sustituido el pseudocódigo incompleto por un flujo de búsqueda de documentos y cliente actual; siete pruebas nuevas, seis pruebas conservadas del sidecar de SQLite y lista de Inspector/llamada de búsqueda superados                                                               | [#1297][pr1297] | El sidecar es un auxiliar ordinario de Python, no un endpoint de MCP                                                                     |
| 09     | Eliminado el bloqueo de Chainlit/Semantic Kernel `mcp<2` ; stdio local actual/HTTP predeterminado y CLI acotada para planes de estudio; 11 comprobaciones de unittest, compilación y comandos documentados superados                                                           | [#1286][pr1286] | El endpoint público de Learn rechazó el descubrimiento moderno; la interoperabilidad heredada explícita y opcional es independiente                        |
| 10     | Unificados los laboratorios del SDK actual y eliminados los árboles obsoletos de Inspector incluidos; 17 pruebas en entornos pip con hashes fijados y uv congelados; listeners reales, Chromium, Git temporal y lanzamiento del editor capturado; prueba de CLI y GUI real de Inspector | [#1290][pr1290] | Inferencia real, Toolkit autenticado/interfaz de Copilot, clonación externa y GUI real del editor sin verificar                             |
| 11     | Añadida una aplicación canónica de base de datos/RAG para las 13 lecciones; 39 pruebas superadas, una omitida por requerir una base de datos activa; regresión de descubrimiento real y comprobaciones de herramientas de Inspector                                                                                 | [#1283][pr1283] | PostgreSQL real/RLS, identidad, embeddings, despliegue y carga sin verificar                                                     |
| 12     | Corregida la configuración de herramientas y los límites de compatibilidad/seguridad; comprobaciones de destinos locales y externos superadas; comprobaciones existentes de calculadora y modernas directas superadas                                                                                   | [#1288][pr1288] | Interfaz actual de la aplicación/OAuth/pasos de nube no ejecutados                                                                                 |

El inventario actual restringido complementa las 77 raíces candidatas originales
con suites compartidas y ejemplos de sustitución recién incorporados. Registra
las dependencias declaradas por separado de los entornos de ejecución probados y el comportamiento
observado en la comunicación. Las lecciones documentales, raíces agregadas, notebooks, auxiliares, clientes y
paquetes de lanzamiento eliminados no se presentan como servidores que se ejecutan de forma independiente.
Las declaraciones y archivos de bloqueo de los SDK actuales se conservan para reproducir
la evidencia nativa registrada, no como garantías permanentes de compatibilidad. Se eliminó la antigua restricción
del valor predeterminado del módulo 09 `mcp<2` . Ninguna declaración conservada
bloquea una corrección para los intervalos de alerta originales; esa conclusión no sustituye
los nuevos análisis de avisos bloqueados. El inventario privado de decisiones de fijación de versiones
distingue las declaraciones reales de SDK de las coincidencias de búsquedas amplias en nombres de proyectos o
propiedades.

## Cambios en el protocolo y las directrices de seguridad

| Requisito             | Implementado o probado                                                                                                             | Límite                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Núcleo sin estado          | Descubrimiento real; `_meta`de solicitud, identidad del servidor, resultados completos; sin negociación inicial heredada/encabezado de sesión en las rutas modernas probadas        | No es una suite exhaustiva de conformidad con el SDK original                                                            |
| Transporte               | Clientes stdio nativos y Streamable HTTP/servidores; enrutamiento HTTP moderno/comprobaciones de resultados                                                  | Las políticas de proxy de producción, navegador, despliegue y origen requieren validación específica del entorno              |
| MRTR                    | Resolución real de entradas a cargo del cliente/integración de proveedores, respuestas tipadas y estado protegido en los ejemplos aplicables                 | La integridad no implica consumo de un solo uso ni idempotencia del efecto; la repetición autorizada exacta puede repetir un efecto |
| Evidencia de descubrimiento      | Los clientes de Python envían explícitamente el descubrimiento, validan `DiscoverResult`, y luego lo adoptan                                                   | El modo forzado `discover()` por sí solo puede devolver datos sintéticos almacenados en caché y no demuestra el tráfico en la red                       |
| Comportamiento de la caché de/resultados   | Las comprobaciones sin procesar cubren `resultType`, los campos de caché, la identidad del servidor, el listado determinista y las entradas no válidas/o ausentes en las suites indicadas       | La normalización del inspector no constituye evidencia de cada campo sin procesar                                                 |
| Paginación              | Catálogo inmutable de 12 recursos, páginas de cuatro elementos, validación del cursor, entradas legibles y errores de cursor/obsoleto o no válido                  | No se afirma que haya semántica de instantáneas para varios escritores en producción                                                      |
| Funciones obsoletas     | Muestreo/Raíces/Distinciones de registro, reemplazos actuales, suscripciones opcionales/al progreso y etiquetado de la extensión Tasks                | No se afirma que se haya implementado o ejercitado cada extensión opcional                                            |
| OAuth y autorización | Responsabilidades del servidor de recursos frente a las del proveedor/de cliente, audiencia/emisor/comprobaciones de ámbito, sin transferencia directa de tokens, CIMD/PKCE/recomendaciones sobre SSRF | No se verificaron la integración interactiva del emisor ni los controles multiinquilino de producción                              |
| Confianza y efectos secundarios  | Autorización vinculada al solicitante, entradas acotadas, mínimo privilegio, contenido de herramientas no confiable y recomendaciones de conciliación                      | No se afirma de forma genérica que los identificadores, las anotaciones o los filtros de contenido hagan cumplir la autorización                         |

Una búsqueda de patrones obsoletos en las fuentes rastreadas arrojó **19** coincidencias, clasificadas en lugar de
eliminarlas a ciegas: cuatro llamadas válidas a C# stdio-builder, seis aserciones de que
faltan los encabezados de sesión, una aserción incrustada sobre el método de muestreo MRTR, una inicialización del generador de claves
RSA y siete usos de/tests de la clase del SDK `ClientSession`
SDK. No demuestran el comportamiento heredado en la red. Las comparaciones históricas,
los modos de compatibilidad externa explícitos, los alias de CLI y las explicaciones
de funciones obsoletas siguen etiquetados deliberadamente.

Una revisión estática independiente y específica de los límites de confianza de producción modificados
informó **que no había nuevas vulnerabilidades de origen con alta confianza dentro del
alcance revisado**. No fue una evaluación general de la línea base, del tiempo de ejecución, de dependencias, de implementación ni
de seguridad formal. La evidencia restringida conserva las limitaciones de los casos extremos del SDK; no se
publicó ningún hallazgo sensible como aviso público.

## Evidencia y lagunas de los análisis

| Comprobación                           | Evidencia actual                                                                                                              | Cualificación                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Intervalos de alertas originales de GitHub    | Los 185 ID originales conciliados en la instantánea del 3 de diciembre: 182 abiertos y tres ya corregidos en la línea base; 182 quedaron limpios localmente       | Estado histórico, no estado actual de las alertas; no cubre avisos nuevos ni se atribuyen cierres en vivo a este trabajo         |
| Auditorías de npm                      | Varias auditorías con alcance definido finalizaron correctamente; varias actualizaciones finales devolvieron HTTP `429`; se conservaron los fallos TLS de los puntos de acceso directos            | **SIN VERIFICAR** cuando fallaron; los grafos anteriores, limitados a seguridad, no son resultados de auditorías de migraciones modernas             |
| NuGet                           | Los análisis de doce proyectos no detectaron vulnerabilidades conocidas en las comprobaciones de los propietarios del código compilado                                           | No demuestra la seguridad de toda la aplicación                                                                        |
| Cargo                           | Seis auditorías nativas finalizaron correctamente tras la corrección; se conservaron las advertencias informativas de mantenimiento                                       | Las coincidencias de avisos y el recuento de instancias de alertas de GitHub son medidas distintas                                     |
| Java dependency-check           | Base de datos de NVD/Acceso a la API incompleto                                                                                            | **SIN VERIFICAR**, no es un análisis limpio                                                                             |
| Python                          | Se conserva la evidencia de auditorías nativas anteriores; los nuevos entornos fijados se restauran y superan las comprobaciones `pip check`                                  | La coherencia de dependencias no equivale a un análisis de vulnerabilidades; los resultados anteriores no certifican todos los entornos finales |
| Compilación opcional del código fuente de Inspector | Anulaciones explícitas del Módulo 10: las auditorías de root, web y launcher devolvieron cero; falló la actualización del subproyecto de CLI por separado `429`/TLS | La versión fuente, la publicación en npm, la CLI, la GUI y la auditoría de todo el árbol son afirmaciones independientes                           |
| CodeQL                          | Las comprobaciones de PR del Módulo 03 superaron cinco análisis de lenguajes; la [`main` ejecución en `5fea3b7`][main-codeql] superó los seis (añade Actions)   | Las ejecuciones observadas no demuestran la configuración de todo el repositorio; los ajustes de la configuración predeterminada están **SIN VERIFICAR**       |
| Secretos                         | El análisis final del árbol de trabajo con datos redactados encontró un JWT de laboratorio sin cambios y caducado; no se confirmó ninguna credencial activa; API inaccesible         | No es una comprobación en vivo de validez de credenciales ni un análisis completo del historial; no hubo rotación ni reescritura del historial                      |

Las comprobaciones de la CLI de Inspector usaron la confirmación oficial del código fuente
`2069a1a4d8c777360621f4c90c04017012bd5fae`. La ejecución de la versión `2.17.0` se estableció a partir de ese código fuente. La paridad con la publicación de npm siguió sin estar disponible.
El Módulo 10 documenta anulaciones acotadas y reproducibles de herramientas opcionales, así como pruebas independientes de la
GUI; esos resultados no certifican el árbol intacto de la CLI usado en otros lugares.
CI, cobertura de actualizaciones y reproducción

## CI, cobertura de actualizaciones y reproducción

[PR #1281][pr1281] añadió validación nativa filtrada por rutas, detección de manifiestos,
dependencias entre suites compartidas y cobertura de Dependabot. Se fusionó en
`main`.

### Evidencia alojada actual en `main`

En `main` la confirmación `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, que incluye todos los PR de migración y de recorrido para principiantes:
:

- El [ejecución de validación de ejemplo][main-ci] (evento push; [la definición del
  flujo de trabajo](.github/workflows/samples-ci.yml)) **se completó correctamente: 29 de 29 trabajos
  superados**. Estos incluyen el trabajo de selección más **28 unidades de ejecución nativas**
  (6 de Cargo, 8 de Maven, 3 de npm, 2 de NuGet y 9 de pip). No se omitió ninguna.
- La [ejecución de CodeQL][main-codeql] superó los **seis** trabajos de análisis: Rust,
  Actions, Python, JavaScript/TypeScript, Java/Kotlin y C#. GitHub informó que
  el evento fue `dynamic`; la configuración efectiva predeterminada sigue
  **SIN VERIFICAR** (consulta [la tabla de ajustes](#historical-security-alert-snapshot-and-local-applicability)).
- Una nueva ejecución local con la misma confirmación superó **50** las regresiones de infraestructura
  (la instantánea anterior registró 49). El informe de selección completo volvió a
  detectar **71** entradas de directorios de/ecosistemas que cubren **99** archivos de manifiesto y de bloqueo
  rastreados, **28** unidades ejecutables y **43** miembros cubiertos
  por una suite compartida.

Los PR posteriores del recorrido para principiantes son en su mayoría documentación, pero cuatro de ellos
(#1323, #1325, #1329 y #1332) también modificaron notebooks, código o tests, y
el PR #1332 modificó el registro de ejemplos. Esos cambios son posteriores a la evidencia del rastreador del módulo, previa a la fusión; la ejecución alojada satisfactoria en
los cubre. `main` Esa ejecución no demuestra el acceso a proveedores en vivo, el comportamiento de las herramientas gráficas o de las tecnologías de asistencia, la privacidad de los archivos de tokens en Windows ni todos los ejemplos integrados en la documentación.
Los módulos 00, 01 y 12 no tienen una unidad de ejecución alojada; su evidencia son las comprobaciones locales y en línea anteriores registradas arriba, no la matriz alojada.
Evidencia histórica anterior a la fusión
En la instantánea de código fuente integrada anterior
los candidatos originales de auditoría conservan clasificaciones explícitas.
Las entradas de directorios de ecosistemas detectadas cubren los manifiestos y archivos de bloqueo rastreados.

### Evidencia histórica anterior a la fusión

En la instantánea de código fuente integrada anterior (`a76d99d1…`):

- **77** los candidatos originales de auditoría conservan clasificaciones explícitas.
- **71** Las entradas de directorios de ecosistemas detectadas/cubren **99** los manifiestos rastreados
  y los archivos de bloqueo.
- **28** Las unidades de ejecución nativas se cubren a sí mismas y a los **43** miembros de la suite compartida
  ; ninguna de esas 71 entradas se descarta sin indicarlo.
- **49** Las regresiones de infraestructura superaron las comprobaciones, incluida la cobertura real del YAML de Dependabot,
  el enrutamiento del cliente independiente/del ayudante de paginación/y las rutas de soluciones rastreadas
  .
- El inventario estático regenerado encontró **72** declaraciones de dependencias y
  archivos de Python **96** analizados sintácticamente. El análisis de sintaxis no equivale a ejecutar el programa.

Los recuentos usan denominadores distintos y explícitos. Una suite compartida no se repite
por cada proyecto de producción. El flujo de trabajo no ejecuta todos los ejemplos de Markdown integrados;
la evidencia independiente de cuatro lenguajes del Módulo 01 no debe
presentarse como cobertura de la matriz alojada.

Las matrices exactas de argumentos para instalar/compilar/y probar cada unidad se mantienen en
[el registro de ejemplos](../../.github/samples.json) y se explican en
[la documentación del ejecutor](.github/scripts/README.md). Los comandos ausentes, las salidas distintas de cero
y el descubrimiento de pruebas vacío hacen que la ejecución falle en vez de omitirse.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

El comando anterior crea un informe de selección local; no confirmes los registros generados
ni las exportaciones autenticadas. La compilación de sintaxis de Python no es una compilación de paquete,
y una selección satisfactoria no implica que la matriz de aplicaciones también lo sea.

La [primera ejecución de integración][initial-ci] falló por una ruta de solución incorrecta del Módulo 04
y por los manifiestos 08/10 anteriores ausentes del Módulo 08. Estos últimos los aportaron
sus migraciones. Una segunda ejecución confirmó el defecto de la ruta de solución. Fue
corregido en el PR #1281, con una prueba de regresión que falla antes de la corrección. La
segunda ejecución superó sus otros 28 trabajos, incluidos los reemplazos de los módulos 08/10.
La [ejecución corregida sobre las fuentes combinadas][final-ci] validó la revisión previa a la fusión
`a76d99d1…`: **ÉXITO, se superaron los 29 trabajos**. Estos comprendían el trabajo de descubrimiento
e infraestructura, además de las **28 unidades de ejecución nativa**. Ningún trabajo estaba
pendiente, cancelado, fallido ni omitido cuando se leyó el resultado final. Las
omisiones documentadas de casos de prueba, como el de la base de datos activa, siguen vigentes; los trabajos exitosos no
demuestran cobertura de integración en vivo ni de todos los ejemplos incluidos en la documentación.

### Historial de integración

Los PR de los módulos se prepararon como pilas nativas y PR independientes, y después se fusionaron
en `main` el 3 de diciembre de 2026. Se conserva el orden anterior de revisión como
referencia:

- Pila nativa **1287**: [#1278][pr1278] y después [#1284][pr1284].
- Pila nativa **1299**: [#1279][pr1279], [#1289][pr1289], y después [#1301][pr1301];
  La suite .NET del módulo 04 utiliza la función auxiliar del módulo 03.
- Pila nativa **1300**: [#1277][pr1277] y después [#1290][pr1290].
- Los PR de los módulos restantes eran independientes. Las actualizaciones de documentos históricos en la raíz
  están en [#1280][pr1280]; este informe y la infraestructura de CI están en
  [#1281][pr1281].

Base de la pila/orden/cabecera/las salvaguardas de la cola se comprobaron antes del registro y las
poscondiciones exactas se verificaron después. El registro de la pila **no** fusionó por sí mismo
PR, habilitó la fusión automática, descartó alertas, cambió la base de ramas de otros propietarios ni modificó
la configuración. Las fusiones posteriores constan en el historial de los PR.

## Documentación y trabajo operativo pendiente

Las referencias locales ausentes y los destinos retirados que se habían confirmado originalmente se
repararon o eliminaron mediante los PR de sus respectivos módulos. Los enlaces de reemplazo se
comprobaron, no se supusieron. Los destinos con acceso restringido/condicional siguen
explícitamente sin verificar. La evidencia de lint limitada a un ámbito no demuestra que todo el repositorio esté
libre de problemas: los hallazgos de formato conservados, especialmente las líneas largas en los módulos 01/02/04 y
en algunos materiales avanzados, se detallan en los PR correspondientes. Una revisión completa
de enlaces Markdown previa a la fusión resolvió **818 referencias locales** en **174
documentos**. De **449 destinos externos**, **441** respondieron correctamente; ocho siguen
sin verificar debido a respuestas denegadas/condicionales, tiempos de espera de red o dos
páginas de navegación social de GitHub que devuelven HTTP 404 a usuarios anónimos. No se certificaron los anclajes, el HTML sin procesar,
las URL de ejecución ni el comportamiento de la interfaz con sesión iniciada. Una revisión independiente exclusivamente local
de los documentos en inglés durante esta actualización (fuera de `translations/` y
`translated_images/`) encontró **1.520 referencias a archivos locales** en **175 documentos**
y ningún destino realmente ausente; el único elemento señalado es un falso positivo
causado por un bloque de código delimitado en `03-GettingStarted/10-advanced/README.md`. Se utilizó un
método de recuento distinto al de las cifras históricas anteriores, por lo que los dos conjuntos no son
comparables, y no se volvieron a comprobar los enlaces externos, que siguen **SIN VERIFICAR**
para el estado posterior a la fusión.

Cada fuente Markdown en inglés modificada requiere una nueva traducción después de la revisión. Cada
PR de módulo y del recorrido para principiantes enumera sus rutas de origen exactas; el
final de acceso restringido `retranslation-paths.json` reúne todas las rutas de los PR de migración. Esta
actualización también modifica `README.md`, `changelog.md` y `REMEDIATION_REPORT.md`.
No edite manualmente las traducciones generadas. En el `main` commit `5fea3b7`, ningún commit
ha modificado `translations/` desde el 2 de diciembre de 2026, por lo que las copias traducidas están retrasadas respecto a
los cambios en inglés fusionados. Solo `samples-ci.yml` está bajo seguimiento en
`.github/workflows/`; el flujo de trabajo de traducción que `AGENTS.md` hace referencia a
no está presente en esta copia de trabajo. Los responsables deben confirmar el proceso de
Co-op Translator que se mantiene, en lugar de suponer que se ejecutó la regeneración.

Las acciones pendientes requieren un responsable autorizado o un entorno aprobado:

1. Ahora que los PR están fusionados, vuelva a ejecutar todas las exportaciones paginadas de alertas y nuevos
   análisis nativos de avisos de seguridad, y compárelos con la instantánea histórica anterior.
   No considere que los parches fusionados equivalen a alertas cerradas. Reconcilie los tres
   registros cuya línea de base está desactualizada antes de descartar cualquier alerta.
2. Confirme el análisis de secretos, la protección de pushes, la configuración de actualizaciones de seguridad y
   la cobertura efectiva de CodeQL. Siga las indicaciones de MSRC para los informes sensibles.
3. Complete las comprobaciones del emisor en vivo/PKCE/CIMD, base de datos/RLS, modelo, nube/proxy, interfaz de usuario y
   despliegue con recursos y credenciales aprobados. No considere que los mocks
   o los datos de prueba de loopback equivalen a esas integraciones.
4. Examine las limitaciones de los SDK originales y la evidencia de análisis bloqueada, y verifique la
   suite de conformidad completa antes de afirmar que existe conformidad total.
5. Regenere las traducciones mediante el proceso mantenido y confirme que se
   ejecutó, ya que los cambios fusionados en inglés aún no se reflejan en ellas.

**En resumen:** los cambios de la migración y del recorrido para principiantes se han fusionado en
`main`. En `5fea3b7`, las ejecuciones alojadas de validación de Sample (29 de 29 trabajos) y CodeQL
(seis de seis análisis) tuvieron éxito, los ejemplos didácticos propios tienen reemplazos actuales
que funcionan sin conexión y se han documentado las lagunas pendientes. No se ha vuelto a consultar el estado actual
de la pestaña Security para este informe: las 182 alertas abiertas
de la instantánea histórica son anteriores a las fusiones y no representan un recuento actual.
La certificación completa del despliegue, el escáner y el protocolo **no está acreditada**.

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