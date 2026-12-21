# Buenas prácticas y optimización

Esta lección se basa en [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0**, y el Inspector opcional **2.18.0**.
Completa la [solución compartida](../solution/README.md) antes del proyecto final.
Reserva entre 45 y 90 minutos, sin contar la configuración y el aprovisionamiento. Revisa primero los
laboratorios anteriores. Las tareas de recuperación en vivo, bases de datos, empaquetado y nube requieren
sus respectivas dependencias opcionales.

## Objetivos de aprendizaje

- Aplica optimizaciones de rendimiento basadas en mediciones.
- Refuerza los límites de la aplicación, la identidad, la red y la base de datos.
- Diseña patrones de implementación escalables.
- Establece procedimientos de supervisión, mantenimiento y recuperación.
- Controla los costos sin ocultar fallos.
- Contribuye mejoras reproducibles a la comunidad de MCP.

## Optimiza a partir de evidencias

Mantén intactos los límites de las consultas con nombre y de los inquilinos mientras ajustas el rendimiento. Empieza con
los planes de consulta, la espera del pool y la latencia del proveedor en un conjunto de datos conocido. Conserva los resultados exactos
y el aislamiento de inquilinos al comparar un índice, una caché o un cambio de clasificación.

No desactives globalmente los análisis secuenciales, no configures ajustes privilegiados del servidor en
conexiones normales del pool ni amplíes los límites del pool basándote únicamente en la cantidad de CPU. Ten en cuenta
cada réplica, proceso de ingesta, tarea de mantenimiento y cuota de servicios posteriores.
Los tiempos de espera y la cancelación deben revertir las transacciones y liberar las conexiones.

El almacenamiento en caché añade un nuevo límite de datos. Asocia los resultados con claves basadas, según corresponda, en el inquilino, la identidad/política relevante para la autorización
y su versión, los argumentos de la consulta y la versión del modelo/corpus.
Limita el tamaño y la duración de la caché. La revocación y las actualizaciones de datos requieren invalidación.
La aplicación didáctica evita intencionalmente una caché global de resultados/incrustaciones a nivel de proceso,
para que ninguna caché oculta pueda filtrar los resultados de un almacén a otro.

## Conserva intacto el modelo de seguridad

Revisa el [laboratorio de seguridad](../02-Security/README.md) antes de exponer cualquier punto de conexión
de red. Una lista de verificación de producción incluye metadatos de OAuth/PKCE/indicadores de recursos actualizados,
validación exacta de las respuestas del emisor, verificaciones de audiencia, ausencia de transferencia directa
de tokens, protección de Host/Origin/DNS, privilegios mínimos, SQL parametrizado,
claves seguras para inquilinos y pruebas negativas reales de RLS.

Ningún argumento de modelo/herramienta concede acceso al almacén. Un identificador de continuación debe ser
explícito, estar vinculado al llamante, tener un alcance definido, caducar y poder revocarse; además, se debe volver a comprobar la autorización
en cada uso. Nunca conviertas requestState, el descubrimiento, un ajuste de base de datos
o una conexión persistente en una credencial de identidad.

Mantén separadas las identidades de tiempo de ejecución, ingesta, migración, copia de seguridad e implementación.
Rota las credenciales mediante el flujo de trabajo aprobado para operadores y verifica que las credenciales/identificadores
antiguos ya no funcionen. No rotes credenciales reales ni debilites
la configuración de seguridad como parte del comando de prueba predeterminado de un tutorial.

## Planifica operaciones fiables

Promueve artefactos inmutables junto con su revisión de origen, resolución de dependencias,
pruebas ejecutadas y deficiencias conocidas. Vuelve a comprobar el comportamiento del protocolo tras las
actualizaciones del SDK: el descubrimiento, los tipos de resultados obligatorios, los errores de versión, MRTR y los metadatos
de las solicitudes son comportamientos observables, no una simple casilla de verificación de la versión del paquete.

Mantén un manual de procedimientos de copia de seguridad/restauración probado, un plan de conmutación por error, un artefacto
de reversión, un responsable de guardia, una política de retención y una política de reintentos limitada. Presupuesta los registros,
el almacenamiento/los índices de la base de datos, las incrustaciones, las redes y la capacidad inactiva. Un error del proveedor
no autoriza a devolver incrustaciones inventadas ni a afirmar que se obtuvo un resultado vacío
correcto.

La implementación en la nube, la interoperabilidad con el host y los objetivos de nivel de servicio requieren
comprobaciones en el entorno correspondiente.

## Evaluación del proyecto final

| Tarea | Evidencia de aceptación |
| --- | --- |
| Iniciar el cliente oficial | Descubrimiento actual y un informe estructurado con los totales esperados de datos iniciales |
| Demostrar MRTR | Ronda de preguntas sin trabajo en la base de datos; resultados de aceptación y cancelación |
| Rechazar un almacén no autorizado | Ninguna llamada al repositorio/proveedor y un error explícito |
| Verificar la vinculación de SQL y el contexto | Pruebas de contrato sin conexión y una prueba real de RLS con un pool de una sola conexión |
| Comparar la recuperación | Resultados semánticos/híbridos autorizados y un conjunto de relevancia medido con incrustaciones reales |
| Ajustar una consulta | Planes antes/después, misma corrección y datos de latencia realistas |
| Empaquetar la aplicación | Contenido de la imagen revisado, ejecución sin privilegios de root y sin credenciales incrustadas |
| Diseñar la implementación remota | Límite de token/Origin/inquilino probado antes de exponer la entrada |
| Practicar las operaciones | Resultado de restauración, criterios de reversión, responsable de alertas y telemetría redactada |

Completa cada comprobación aplicable antes de considerar terminado el proyecto final.
Aprobar solo la suite sin conexión no demuestra el comportamiento de la base de datos/nube en vivo
ni la preparación para producción.

## Contribuye de forma responsable

Envía cambios con una reproducción mínima, la revisión actual del SDK/especificación, comandos de prueba explícitos
y la fuente de cada ejemplo. Usa la
[guía de contribución](../../CONTRIBUTING.md) y la
[política de seguridad](../../SECURITY.md) del repositorio para usar el canal de reporte adecuado.

Para seguir trabajando, añade un informe empresarial de alcance limitado o evalúa una estrategia
de recuperación distinta. No amplíes el servidor para admitir SQL arbitrario solo
para que la demostración sea más flexible.

## Lo que aprendiste

El recorrido completo combina la mecánica actual de MCP, autoridad explícita, un modelo
de base de datos coherente, adaptadores de recuperación reales y operaciones basadas en evidencias.
[Anterior: supervisión](../11-Monitoring/README.md) |
[Siguiente: módulo 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->