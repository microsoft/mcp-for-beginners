# Supervisión y observabilidad

Esta lección está dirigida a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0** y el Inspector opcional **2.17.0**.
Comienza con la telemetría que ya generan
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) y [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Dedica entre 45 y 90 minutos, sin contar la configuración y el aprovisionamiento. Completa
[las pruebas](../08-Testing/README.md); el ejercicio opcional en la nube también requiere
un recurso de Azure Monitor aprobado y un exportador configurado por separado.

## Objetivos de aprendizaje

- Planificar la integración con Application Insights.
- Diseñar registros estructurados que protejan la privacidad.
- Recopilar métricas de rendimiento significativas.
- Configurar alertas útiles.
- Crear paneles operativos.
- Establecer guías de procedimientos para resolver incidentes.

## Observar la ruta local implementada

El envoltorio de la operación de la herramienta mide el tiempo transcurrido con un reloj monótono y
registra un nombre de herramienta estable y la duración en stderr. Los errores previstos registran un tipo
de fallo; los adaptadores de bases de datos y proveedores ocultan detalles privados de la respuesta en el
error que recibe la herramienta. El proceso nunca imprime diagnósticos en el canal stdout
de MCP.

`tool_finished` significa que la operación terminó, **no** que haya tenido éxito. Correlaciona
con `tool_failed` y el resultado de la herramienta; no uses el recuento de eventos finalizados
como métrica de éxito. Un exportador de producción debería registrar una etiqueta de resultado explícita y acotada
y la correlación de solicitudes en un único evento/tramo.

La herramienta de informes también escribe un recuento de filas saneado (`sales_summary row_count=N`)
en stderr mediante el mismo registrador para operadores. No envía notificaciones de registro del protocolo,
porque la capacidad de registro de MCP está obsoleta en 2026-07-28.
Una solicitud que proporciona la clave de metadatos `io.modelcontextprotocol/logLevel`
tampoco recibe ninguna, y no se modifica el registro de operadores ni se establece
un estado de registro persistente.

Ejecuta la prueba de cable para observar ese comportamiento. Captura stderr del servidor
y comprueba que stdout solo contenga JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Estas son señales operativas, no un almacén de eventos duradero con calidad de auditoría ni
una prueba independiente de autorización. Nunca incluyas valores SQL, prompts sin procesar,
vectores, tokens, DSN, datos de clientes ni resultados sensibles de herramientas en la telemetría.

## Agregar Application Insights como ejercicio explícito

Un **exportador** envía telemetría de una aplicación a un servicio de observabilidad.
Application Insights es el servicio de Azure que se usa en este ejercicio opcional.
Un **histograma** agrupa mediciones en rangos y ayuda a mostrar su distribución.

En un entorno de Azure aprobado, sigue las indicaciones actuales de
[Azure Monitor OpenTelemetry Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Elige y fija una distribución compatible de Azure Monitor en un cambio de dependencias aparte y revisado;
luego configúrala una vez al iniciar el proceso. Esta aplicación local
no instala un exportador en la nube ni simula haber transmitido telemetría.

1. Identifica el recurso de Application Insights aprobado y las políticas de retención y acceso.
   Proporciona la configuración del exportador mediante ajustes protegidos del proceso.
1. Instrumenta la entrada/salida de las herramientas, la adquisición de conexiones del grupo, la ejecución de SQL y las
   llamadas al proveedor con tramos padre/hijo. No registres instrucciones de base de datos ni cuerpos de solicitudes
   que contengan valores sensibles.
1. Asocia los eventos locales de resultado/duración con contadores e histogramas que tengan etiquetas acotadas
   de herramienta/estado. No incluyas ID de tiendas/clientes/productos en las etiquetas de métricas.
1. Verifica la propagación del contexto en solicitudes simultáneas y cancelaciones; ningún contexto de usuario
   o inquilino debe seguir asociado a una conexión/tarea reutilizada.
1. Genera un éxito sintético, una tienda denegada, un tiempo de espera agotado y un fallo del proveedor.
   Confirma la recepción, la redacción, el muestreo y el comportamiento de vaciado/cierre.

Este ejercicio requiere que instales y configures un exportador y confirmes
que Application Insights recibe los eventos. Sigue las API actuales del
SDK/exportador instalado en lugar de copiar una instrumentación especulativa.

## Elige métricas que respondan preguntas operativas

| Pregunta | Señal | Comprobación antes de alertar |
| --- | --- | --- |
| ¿Los usuarios reciben informes? | Llamadas por herramienta/resultado y proporción de errores | Recuento mínimo de solicitudes y telemetría ausente |
| ¿Está saturada la base de datos? | Espera del grupo y duración de comandos | Número de réplicas, máximo del grupo y límite de conexiones de la base de datos |
| ¿La búsqueda está más lenta? | Latencia/errores 429 del proveedor y duración de consultas | Cuota, tamaño del corpus de vectores y plan del índice |
| ¿Se está sondeando un límite? | Eventos de tienda/token/origen denegados | Correlación y falsos positivos sin exponer secretos |
| ¿Una versión introdujo una regresión? | Comparación de latencia/errores por revisión | Mezcla de solicitudes, intervalo y tamaño de muestra similares |

Un panel debe mostrar el volumen de solicitudes, los errores, los percentiles de latencia, la espera de la base de datos,
la limitación del proveedor y la revisión del despliegue. Distingue la ausencia de actividad
de la telemetría ausente. Usa valores de referencia medidos y objetivos de nivel de servicio,
no umbrales inventados de porcentaje/latencia copiados de un ejemplo.

## Crea una guía de procedimientos útil

Para cada alerta, registra el servicio afectado, la gravedad, el responsable, la consulta de triaje,
la mitigación segura, la vía de escalamiento y la verificación de recuperación.

Ante un aumento de errores de herramientas, compara los resultados de las herramientas con los fallos del grupo/proveedor.
Para respuestas lentas, separa la adquisición de conexiones, el tiempo de base de datos, el tiempo de generación de embeddings
y el tiempo del host/gateway. Ante un problema de aislamiento, restringe el acceso mediante el
proceso aprobado y conserva evidencia saneada; nunca desactives RLS para restablecer
la disponibilidad.

Un fallo del exportador no debe parecer silenciosamente una inactividad saludable. Supervisa
los fallos de exportación/vaciado de manera independiente y define una política acotada de almacenamiento en búfer/descarte.
Las credenciales de auditoría y supervisión deben tener los privilegios mínimos y una retención limitada.

## Ejercicio

Captura un informe local satisfactorio, una tienda denegada y un fallo de dependencia
sin registrar argumentos privados. Redacta un panel y una regla de alerta a partir de
esos campos de eventos. Para el ejercicio en la nube, observa los mismos casos sintéticos
en el recurso previsto.

Comprueba tu comprensión: `tool_finished` incluye tanto las operaciones satisfactorias como las fallidas.
No puede servir por sí solo como contador de éxitos.

## Lo que aprendiste

La telemetría es útil cuando conserva los límites de las solicitudes, la privacidad y el significado
de los resultados. [Anterior: despliegue](../10-Deployment/README.md) |
[Siguiente: prácticas recomendadas](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->