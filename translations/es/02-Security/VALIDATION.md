# Evidencia de migración del módulo 02

Observado el **3 de diciembre de 2026 (UTC)**. Este informe abarca las lecciones en inglés
del módulo 02 y `samples/cimd-dcr-auth`, no todo el currículo.
La migración se basa en la actualización de dependencia independiente de
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
No fusiona, modifica ni reemplaza esa solicitud de incorporación de cambios.

## Objetivo y procedencia

- Protocolo: [MCP `2026-07-28`][spec], la última revisión estable oficial
  observada en la fecha de validación.
- Entorno de ejecución: Node.js **26.14.0**, npm **11.21.3**.
- SDK oficial de TypeScript: server/client/core **2.4.0**, adaptador de Node
  **2.1.2**, adaptador de Express **2.0.2**.
- Inspector: **2.17.0**, compilado a partir del código fuente de la versión oficial en el commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  El `--version` de la CLI compilada devuelve `2.17.0`.

El ejemplo sigue las declaraciones verificadas del SDK y estas fuentes upstream:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([fábrica de servicio moderna][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([registro de primitivas y desafíos de ámbito][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([orquestación de OAuth y vinculación del emisor][oauth]).

Estas son referencias de código fuente, no afirmaciones de que el ejemplo del curso se haya copiado
de un ejemplo upstream. Las pruebas del curso son código de integración original.

## Resultados de comandos nativos

Ejecutado desde `02-Security/samples/cimd-dcr-auth` con el entorno de ejecución anterior:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Comprobación | Resultado observado |
| --- | --- |
| Instalación limpia del archivo de bloqueo | Aprobado |
| Compilación estricta de TypeScript | Aprobado |
| Pruebas nativas | 21 aprobadas, incluidas las 12 pruebas originales |
| Integración con la CLI real de Inspector | 1 aprobada: listar herramientas, invocar ambas herramientas |
| Auditoría npm nativa anterior | Código de salida 0; no se encontraron vulnerabilidades |
| Actualización final de la auditoría | NO VERIFICADO: HTTP 429; error TLS directo del registro |

`test:inspector` requiere que `INSPECTOR_CLI` indique el punto de entrada de la CLI 2.17.0 instalada o compilada
a partir del código fuente. Ejecuta ese archivo con el mismo ejecutable de Node
que el ejecutor de pruebas. No instala Inspector globalmente ni
utiliza las credenciales de OAuth guardadas de una persona.

No se validó el artefacto npm de Inspector: el registro configurado
no proporcionó el artefacto 2.17.0 durante la preparación de la auditoría. La ejecución
correcta aquí es evidencia de la **compilación a partir del código fuente** oficial, no prueba
de que `npx` resuelva esa versión en todos los registros.

La actualización final de avisos de seguridad contra el registro configurado devolvió HTTP
`429 Too Many Requests`. Una solicitud aparte a `registry.npmjs.org` no pudo completar
la negociación TLS; no se desactivó la verificación TLS. Una auditoría anterior exitosa
no encontró vulnerabilidades, pero ninguna de las dos actualizaciones fallidas constituye una auditoría limpia.

## Qué prueban las pruebas

El servidor de recursos usa la misma fábrica de aplicaciones y el mismo verificador JWT en
las pruebas y durante el inicio normal. No hay una omisión de autenticación en producción.
El emisor aislado existe únicamente bajo `test/` y genera claves de firma nuevas
para cada fixture.

- HTTP real `server/discover`, `tools/list` y ambas operaciones `tools/call`;
  metadatos de solicitud modernos y encabezados reflejados.
- `resultType: "complete"`, indicaciones privadas de caché para descubrimiento/listado, versión
  no compatible `-32022`, rechazo de la inicialización heredada y `405` para
  operaciones GET/DELETE de estilo de sesión.
- Verificación de JWT, autorización ausente y mal formada, expiración, emisor,
  audiencia, identidad del cliente, ámbitos y comportamiento de Host y Origin.
- `403 insufficient_scope` con un desafío de ámbito detectable antes de que se ejecute
  `greet`; `registration-info` sigue disponible para los llamadores verificados.
- Intercambio de código de autorización S256 del SDK oficial con indicadores de recursos.
  El emisor de prueba vincula el código con su desafío, cliente, URI de redirección
  y recurso; luego emite un JWT real aceptado por el servidor de recursos.
- Comprobaciones del emisor RFC 9207 antes del intercambio, comparación exacta del emisor y
  registro asociado a la clave del emisor al seleccionar otro servidor de autorización.
- Compatibilidad de solicitud/respuesta DCR, estructura del identificador/documento CIMD y
  conservación de los errores del servicio como errores, en lugar de tratarlos como un éxito de
  autenticación o como una alternativa de token de usuario no válido.

Este ejemplo no anuncia recursos, prompts, suscripciones, identificadores de estado de aplicación ni interacciones
con MRTR. Sus requisitos de seguridad se explican en las lecciones, pero no se presentan como cobertura de pruebas implementada.


## Documentación y límites de cobertura

Las seis lecciones de seguridad en inglés y el README del ejemplo identifican la revisión objetivo
y las fuentes actuales de autorización y seguridad. Se incluyen las reparaciones de los
enlaces de referencia proporcionados. Las traducciones y las imágenes traducidas no se modifican;
el flujo de trabajo de traducción debe regenerarlas a partir de estas fuentes en inglés.

Fuentes para la traducción, relativas a `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

El lint estándar de Markdown con alcance limitado sigue **fallando** debido a problemas de formato existentes:
659 hallazgos frente a 666 en la línea base de seguridad sin cambios, en los
siete documentos originales. Una comparación aparte que excluye la longitud de línea
encuentra 272 frente a 278 hallazgos. La migración no afirma que el lint
dé un resultado limpio ni suprime reglas de lint de todo el repositorio.

La auditoría de enlaces de Markdown con alcance limitado resolvió los 37 enlaces a archivos locales y comprobó
los nuevos anclajes de modelos de solicitud. De las 77 URL externas distintas, 75 respondieron
correctamente. La página ISO 27001 devolvió HTTP 403 y el artículo de Microsoft
Tech Community sobre API Management enlazado devolvió HTTP 400; ambos quedan
**sin verificar**, no confirmados como rotos ni contabilizados silenciosamente como aprobados.
Los enlaces HTML sin procesar, las URL dentro de bloques de código y los anclajes no relacionados no
formaron parte de esta comprobación.

Las pruebas de OAuth simulan el consentimiento y las redirecciones con un emisor de bucle local.
No son una prueba real con un proveedor de identidad y un navegador. El alojamiento y la obtención de CIMD mediante HTTPS pública,
el consentimiento real de los usuarios, la configuración del panel del proveedor,
la política de tokens de actualización, el despliegue en la nube y la
aplicación de controles de SSRF/egreso en producción siguen **sin verificar**. Usa un proveedor de autorización mantenido
y aplica las [pautas de autorización actuales][auth] y las [pautas de seguridad][security]
antes del despliegue.

La auditoría de dependencias es un resultado puntual del gestor de paquetes, no una
certificación de seguridad, una resolución de las alertas de GitHub ni una auditoría del comportamiento de cada
herramienta. Los registros de alertas sin procesar y los datos privados de auditoría no se incluyen
en este informe público.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->