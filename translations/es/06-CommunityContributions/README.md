# Comunidad y contribuciones

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermedio. **Tiempo estimado:** 20–40 minutos, sin contar la configuración.
El [ejercicio práctico opcional sobre CSV](samples/python/README.md) requiere un tiempo
estimado de 45–90 minutos, sin contar la configuración.

**Antes de empezar:** Completa [Temas avanzados del módulo 05](../05-AdvancedTopics/README.md),
o repasa sus lecciones según sea necesario. Debes saber cómo un cliente MCP llama a una
herramienta de un servidor y sentirte cómodo leyendo funciones de Python y JSON. Para el
ejercicio opcional, también necesitas una terminal y Python; el README de ejemplo
incluye instrucciones de configuración.

[![Cómo contribuir a MCP: herramientas, documentación, código y más](../../../translated_images/es/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Selecciona la imagen para ver la lección. Usa la fuente con versiones que aparece a continuación cuando
el video muestre una sintaxis antigua del SDK o procedimientos de contribución.

## Resumen

Contribuye al Model Context Protocol (MCP) mediante documentación, informes de
problemas, correcciones del kit de desarrollo de software (SDK) y servidores
mantenidos de forma independiente. Esta lección combina orientación para la comunidad con una herramienta ejecutable para
valores separados por comas (CSV), un formato de texto para datos tabulares.

Un SDK es una biblioteca que te ayuda a implementar el protocolo. El ejemplo usa
el SDK de Python `mcp==2.3.0` y CPython `3.13.17`. La versión del paquete y la
revisión del protocolo son identificadores diferentes.

## Objetivos de aprendizaje

Al final de esta lección, podrás:

- Encuentra la comunidad y el canal de contribución de MCP adecuados.
- Distingue los cambios de especificación de las contribuciones a SDK y servidores.
- Ejecuta y explora una herramienta MCP personalizada.
- Prepara una contribución bien delimitada con pruebas reproducibles.
- Explica cómo compartir un servidor sin inventar una API de paquetes a nivel de protocolo.

## El ecosistema de la comunidad MCP

Los responsables del mantenimiento del protocolo, los responsables del mantenimiento del SDK, los autores de servidores, los proveedores de integraciones
y los usuarios contribuyen en distintos repositorios. Empieza por la guía de
contribución del proyecto en lugar de asumir que se aplica un único proceso en todas partes.
Un **issue** describe un problema o una propuesta; una **solicitud de cambios (PR)** propone
un cambio específico para que otros lo revisen. Un servidor expone operaciones llamadas
**herramientas**, y un cliente solicita esas operaciones en nombre de su anfitrión.

### Canales y recursos oficiales

- [Organización de GitHub de MCP](https://github.com/modelcontextprotocol)
- [Documentación de MCP](https://modelcontextprotocol.io/)
- [Especificación de MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Canales de comunicación de MCP](https://modelcontextprotocol.io/community/communication)
- [Grupos de trabajo y de interés](https://modelcontextprotocol.io/community/working-interest-groups)
- [Servidores de referencia](https://github.com/modelcontextprotocol/servers)
- [Descripción general de los SDK oficiales](https://modelcontextprotocol.io/docs/sdk)
- [Registro de MCP](https://modelcontextprotocol.io/registry/about)

### Recursos de la comunidad

Directorios mantenidos por la comunidad, como
[Servidores MCP increíbles](https://github.com/wong2/awesome-mcp-servers) y
[PulseMCP](https://www.pulsemcp.com/), te ayudan a descubrir proyectos. No son
pruebas de que un servidor sea seguro, reciba mantenimiento o sea compatible con tu entorno.
Revisa su código fuente, el historial de versiones, los permisos solicitados y las pruebas.
Usa la página oficial de comunicación para encontrar los canales de debate actuales
en lugar de confiar en una invitación o etiqueta sin verificar.

## Contribuir a MCP

### Elige la contribución adecuada

Un **esquema** describe la estructura de los datos. Una **prueba de regresión** detecta un
problema observado anteriormente si vuelve a presentarse.

| Contribución | Evidencia que debe incluir |
| --- | --- |
| Especificación o esquema | Problema, revisión, debate grupal, prototipo |
| Corrección de errores del SDK | Versión exacta, reproducción, prueba de regresión fallida |
| Documentación | Corrección respaldada por fuentes, enlaces, ejemplos ejecutables |
| Nueva herramienta o servidor | Versiones, esquemas, límites, pruebas, instalación |
| Apoyo comunitario | Detalles de reproducción sin datos privados |

Usa la guía de contribuciones de la especificación para cambios en el protocolo, el
rastreador de problemas del SDK afectado para errores del SDK y la guía del
repositorio de documentación para correcciones de documentación. Los servidores nuevos pueden estar en sus propios repositorios.

La documentación, la clasificación de incidencias, las pruebas, la mentoría y las mejoras de accesibilidad
también son contribuciones valiosas. Sigue el código de conducta, la licencia,
los requisitos de contribución y la política de divulgación de asistencia de IA de cada repositorio.

### Proceso de contribución a la especificación

La [guía oficial de contribuciones](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
exige pruebas concretas de implementación y canaliza las propuestas a través del
[proceso de Propuestas de Mejora de Especificaciones (SEP)](https://modelcontextprotocol.io/community/sep-guidelines).
Debate una propuesta con el grupo de trabajo pertinente antes de redactarla y
consigue patrocinio antes de marcar una solicitud de incorporación de cambios de SEP como lista para revisión.

En la fecha de consulta, solo los miembros de la organización `modelcontextprotocol` de GitHub
pueden abrir solicitudes de incorporación de cambios en el repositorio de especificaciones.
Los no miembros deben usar sus plantillas de incidencias o grupos de trabajo para que se
considere un cambio. Esta restricción no es una regla general para los SDK ni los repositorios
de servidores independientes; consulta sus propias guías.

### Configurar el repositorio de destino

Para el trabajo de especificación, sigue las
[instrucciones de configuración](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Usa su `.nvmrc` (versión de Node) y archivo de bloqueo (versiones de dependencias), no los
requisitos de ejecución de un SDK no relacionado. Los nombres de los scripts que aparecen a continuación se verificaron con
[`package.json` en `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Tarea | Script de origen |
| --- | --- |
| Validar el esquema fuente de TypeScript | `npm run check:schema:ts` |
| Regenerar los artefactos del esquema | `npm run generate:schema` |
| Revisar la documentación | `npm run check:docs` |
| Dar formato al código fuente y a la documentación | `npm run format` |
| Vista previa de la documentación | `npm run serve:docs` |

El ejercicio local de CSV no ejecuta estos comandos del proyecto original. Algunos requieren un
shell compatible con POSIX, como Bash; consulta la guía del proyecto original para tu
entorno. No edites manualmente los artefactos de esquema generados.

## Ejercicio de contribución: un servidor CSV local

Una herramienta MCP es una operación expuesta por un servidor, no una subclase de una
«biblioteca estándar» definida por el protocolo. Este ejemplo, creado para el currículo, usa
las API `MCPServer` y `@mcp.tool()` del SDK oficial de Python.

Abra el [ejemplo ejecutable y las instrucciones de configuración](samples/python/README.md).
El ejercicio es opcional: puedes leer las pautas para contribuir y continuar
al Módulo 07 sin instalar nada. Se comunica mediante la entrada y salida
estándar (stdio), un canal local entre procesos.
El código fuente completo está disponible en:

- [Servidor](../../../06-CommunityContributions/samples/python/csv_server.py): resumir CSV, filtrar filas por una
  subcadena literal o convertir filas en registros compatibles con JSON.
- [Cliente](../../../06-CommunityContributions/samples/python/client.py): iniciar el servidor mediante stdio, enviar
  una solicitud de descubrimiento, enumerar su herramienta y probar cada operación.
- [Pruebas](../../../06-CommunityContributions/samples/python/test_csv_server.py): verificar el comportamiento de CSV, las entradas
  acotadas, los fallos visibles y las solicitudes reales del protocolo.

El ejercicio acepta únicamente texto CSV. No obtiene URL, lee archivos locales,
carga modelos ni requiere pandas. La entrada está limitada a 16,384 bytes de UTF-8
(una codificación de caracteres), 100 filas de datos y 32 columnas. Rechaza
encabezados duplicados o en blanco y filas con anchos inconsistentes. Los valores CSV siguen siendo
cadenas: la conversión no infiere
tipos numéricos, ejecuta fórmulas ni modifica archivos.

### Contribuye con una corrección de errores

Supongamos que un filtro CSV trata incorrectamente el valor de búsqueda de un usuario como una expresión regular.
Un `.` literal coincidiría entonces con casi todas las filas en lugar de con un
punto. La
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) de muestra refleja el comportamiento
previsto con una llamada real a una herramienta. Este es un ejercicio curricular, no una afirmación
de que un SDK oficial contenga ese error.

Para una contribución a un proyecto existente:

1. Reproduzca el comportamiento informado con una versión exacta.
2. Añada una prueba de regresión específica que falle antes de la corrección.
3. Realice la corrección mínima y ejecute las comprobaciones prescritas por el proyecto.
4. Describa la causa, el comportamiento esperado y los resultados observados en su PR.

### Extender la herramienta

Elige una mejora, como seleccionar un subconjunto de columnas. Define el
contrato de entrada y salida, conserva los límites existentes, rechaza las columnas desconocidas
y añade una prueba real del cliente antes de cambiar la implementación. No devuelvas
un mensaje de éxito para una operación que no se haya implementado.

El servidor ya implementa el resumen, el filtrado y la conversión. Una operación
de transformación no se anuncia intencionalmente; añadirla es una tarea de extensión,
no una ruta inacabada oculta tras una respuesta satisfactoria.

### Comprender el comportamiento actual del protocolo

MCP `2026-07-28` incluye la versión, la identidad y las capacidades en cada solicitud;
no utiliza un protocolo de enlace de inicialización ni un ID de sesión de MCP. Consulta
[versiones y compatibilidad](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

El cliente de ejemplo solicita `server/discover` para preguntar al servidor qué versiones del protocolo
y capacidades admite. Valida la respuesta y selecciona la revisión
objetivo. De lo contrario, el cliente Python fijado puede usar un resultado de descubrimiento creado localmente,
así que la solicitud explícita comprueba el servidor real. Luego
muestra la herramienta y realiza llamadas stdio reales.

El SDK genera y valida el esquema de entrada de la herramienta (una descripción de
los argumentos aceptados) a partir de su firma de función anotada. La validación de la aplicación
sigue aplicando los límites de bytes UTF-8 y filas.
Un CSV no válido devuelve un resultado de herramienta con error, no datos inventados ni una respuesta
vacía satisfactoria. Las pruebas también comprueban el rechazo de una revisión de protocolo no compatible.

## Crear y compartir servidores MCP

### Usa un SDK oficial

La [descripción general del SDK](https://modelcontextprotocol.io/docs/sdk) enlaza las implementaciones de los lenguajes
y sus niveles de compatibilidad. Para otro lenguaje, empieza por
sus ejemplos actuales y manifiestos de paquetes, en lugar de traducir nombres de clases de Python
a API supuestas.

El ejemplo ejecutable de este módulo está en Python. Para otro lenguaje, sigue su
guía de contribución del SDK y verifica la versión elegida antes de publicarla.

### Compartir código e instrucciones de instalación

Comparte un repositorio de servidor con una licencia, dependencias fijadas, código fuente
ejecutable, pruebas y un README. Documenta su transporte, las revisiones del protocolo
compatibles, los esquemas de entrada/salida, los casos de error, los permisos y los límites de recursos.
Distingue un proceso local stdio de un servicio remoto.

Si distribuye un paquete de Python, siga la
[Guía del usuario de empaquetado de Python](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Use su flujo de trabajo actual `pyproject.toml` y pruebe la instalación del
artefacto generado en un entorno limpio. No dé por sentado que importar un paquete ficticio
`mcp_tools` o `mcp_server` implementa el SDK de MCP. La dependencia del SDK oficial
utilizada aquí es `mcp`.

Este ejercicio no publica un paquete, no envía una ficha al registro ni despliega
un servicio remoto. Publicar requiere una identidad de paquete propia, credenciales
y una revisión de lanzamiento. Nunca incluyas credenciales en el código fuente ni en los registros.

### Usa el Registro MCP existente

El [Registro oficial de MCP](https://modelcontextprotocol.io/registry/about)
ya ofrece el descubrimiento de metadatos de servidores. Apunta a paquetes o
servidores remotos; no es un host de paquetes ni un registro de llamadas a herramientas individuales.
Actualmente está documentado como una vista previa, así que consulta el esquema actual y la
[guía de publicación](https://modelcontextprotocol.io/registry/quickstart)
antes de enviar metadatos.

Para un proyecto comunitario, considera mejorar la documentación o crear un
directorio de solo lectura conforme a su API documentada. No confundas una
demostración CRUD en memoria con un registro de producción. La publicación y
la eliminación requieren verificación de identidad, autorización,
almacenamiento persistente, controles contra abusos y un responsable operativo. Un listado del registro no sustituye la revisión de un servidor.

### Laboratorio: descubrir no es lo mismo que confiar

[Descubrir no es lo mismo que confiar](discover-vs-trust/README.md) (45-60 min,
más una optativa de 15 minutos) compara una ficha del registro, una
tarjeta de servidor, `server/discover` y `tools/list`. Validarás un `server.json` local
con un esquema fijado y sus metadatos de paquete, fijarás las definiciones de herramientas para que un
cambio en la descripción requiera una nueva aprobación y mantendrás el descubrimiento separado del
permiso. La [comparación de extensiones](discover-vs-trust/extensions-comparison.md)
etiqueta Skills, tarjetas de servidor y eventos con la etapa del ciclo de vida en que se publicaron.
No se publica nada en un registro real.

## Buenas prácticas de colaboración y uso compartido

Mantén las solicitudes de cambios enfocadas y responde de forma constructiva a las revisiones. Una revisión útil
comprueba:

- **Claridad:** ¿otro colaborador puede instalar y entender el ejemplo?
- **Corrección:** ¿las pruebas cubren el comportamiento real del protocolo y las rutas de error?
- **Compatibilidad:** ¿se especifican explícitamente el SDK, el entorno de ejecución y la revisión del protocolo?
- **Permisos:** ¿están claros el acceso a los datos, las llamadas externas y los efectos secundarios?
- **Completitud:** ¿están documentados las dependencias, las limitaciones y los comandos?

Comunica de forma privada las preocupaciones de seguridad a través de la política de seguridad
del proyecto objetivo. No publiques detalles no divulgados, tokens, datos privados de CSV ni registros sensibles
de reproducción en una incidencia o PR públicos.

## Conclusiones clave

- Elige el repositorio adecuado y sigue su proceso de contribución actual.
- Usa las API oficiales del SDK e identifica con honestidad los ejemplos del plan de estudios.
- Prueba las operaciones exitosas y los fallos mediante el transporte real.
- Comparte pruebas reproducibles, no afirmes que los ejemplos funcionan si no los has ejecutado.
- Distingue entre la distribución de paquetes, el descubrimiento de servidores y la invocación de herramientas.

## Comprueba lo que has entendido

1. Un servidor devuelve las filas incorrectas para un filtro literal. ¿Dónde informarías
   del problema y qué pruebas ayudarían a una persona encargada del mantenimiento a reproducirlo?
2. ¿Por qué un listado del registro no demuestra que sea seguro ejecutar un servidor?
3. ¿Por qué el ejemplo solicita explícitamente `server/discover`?

<details>
<summary>Respuestas sugeridas</summary>

1. Utiliza el rastreador de incidencias de ese servidor e incluye su versión, una pequeña entrada no confidencial,
   el resultado esperado, el resultado real y los pasos para reproducirlo.
2. Una ficha describe un servidor; no valida de forma independiente su código,
   permisos, mantenimiento o compatibilidad.
3. La solicitud comprueba las versiones y capacidades anunciadas por el servidor real,
   en lugar de confiar en el resultado de descubrimiento creado localmente por el cliente.

</details>

Para practicar, realiza el [ejercicio opcional de CSV](samples/python/README.md), y luego
prueba la mejora en [Amplía la herramienta](#extend-the-tool). Si compartes un
cambio, sigue la política de contribución del proyecto de destino.

## Recursos adicionales

- [código fuente de Python SDK `v2.3.0`](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [guía de contribución de Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [proyectos comunitarios de MCP](https://github.com/topics/model-context-protocol)

## Qué sigue

Anterior: [Temas avanzados](../05-AdvancedTopics/README.md) |
Práctica opcional: [Ejemplo de CSV local](samples/python/README.md) |
Siguiente: [Lecciones de la adopción temprana](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->