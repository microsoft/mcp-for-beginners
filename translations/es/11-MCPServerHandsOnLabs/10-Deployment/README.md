# Estrategias de implementación

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, y el Inspector opcional **2.18.0**.
Esta etapa empaqueta la [aplicación local compartida](../solution/README.md), y luego
define un ejercicio de aceptación independiente para la implementación remota.
Dedique entre 45 y 90 minutos, sin contar la configuración y el aprovisionamiento. Lea
[pruebas](../08-Testing/README.md) primero. La creación de la imagen opcional requiere
Docker; el acceso a una base de datos real requiere el laboratorio 04. La implementación remota es un ejercicio de diseño
que requiere implementación adicional y recursos de Azure aprobados.

## Objetivos de aprendizaje

- Empaquetar el servidor con una compilación de contenedor de varias etapas.
- Planificar la implementación en Azure Container Apps con redes seguras.
- Configurar la disponibilidad y recuperación de PostgreSQL.
- Diseñar canalizaciones de implementación y controles de promoción.
- Escalar a partir de límites de recursos medidos.
- Supervisar las implementaciones y practicar la reversión.

## Empaquetar la aplicación stdio

Lee [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) y
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). La compilación usa CPython 3.13.17,
instala dependencias directas fijadas en un entorno virtual de la etapa de compilación
y copia solo el código fuente de ejecución a una imagen final sin privilegios de root. Excluye `.env`,
los archivos de prueba, las cachés y el entorno virtual local.

Desde `solution`, en una máquina donde hayas elegido instalar Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

El segundo comando es un proceso stdio a la espera de un cliente MCP. No
publica un puerto ni crea un servicio HTTP. Haz que un host compatible inicie
`docker run --rm --interactive` con el reenvío de variables de entorno, o envíale solicitudes
mediante un cliente de prueba. No uses una pseudo-TTY, que puede corromper el encuadre de stdio.

La ruta a la base de datos debe ser accesible **desde el contenedor**; el contenedor
`localhost` no es el receptor de PostgreSQL del host. Usa una conexión privada
aprobada y una configuración TLS adecuada. No expongas una base de datos compartida en
todas las interfaces solo para que el ejemplo se conecte.

Las herramientas de ventas/esquema/estado no necesitan credenciales del proveedor. La búsqueda en el contenedor
también requiere una credencial de Entra no interactiva aprobada o una
identidad administrada en un host adecuado. El inicio de sesión de Azure CLI en el host de un desarrollador
no existe automáticamente en la imagen. Nunca incorpores credenciales en las capas.

Compila, ejecuta y analiza el contenedor en tu entorno. Un Dockerfile sintácticamente válido
no demuestra que la imagen base, los wheels binarios o la red del contenedor
funcionen en todas las plataformas.

## Diseñar una implementación remota en Container Apps

Azure Container Apps espera una carga de trabajo con ingreso/receptor; un proceso stdio
no es un servidor de red. No implementes esta imagen detrás de un ingreso público y
la presentes como un endpoint MCP funcional. **El ingreso** es la ruta por la que las solicitudes de red
entran en un servicio; un **receptor** acepta esas solicitudes en un puerto.

Para el ejercicio de extensión remota, primero implementa y prueba el
[límite de autorización HTTP](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Usa la aplicación Streamable HTTP sin estado actual del SDK oficial, con identidad
dentro del ámbito de cada solicitud. Mantén públicos los metadatos de autorización según sea necesario, protege las rutas de herramientas
y valida Host/Origin en la capa adecuada. No uses afinidad de conexión,
una cookie de sesión ni un inquilino global de instancia para otorgar autoridad.

Con las herramientas de Azure aprobadas y una plantilla de infraestructura revisada:

1. Selecciona la suscripción/grupo de recursos, la región, la red privada,
   el registro y el presupuesto previstos. Revisa los cambios propuestos antes de crear recursos.
1. Compila/analiza una imagen para la extensión HTTP autenticada; registra su resumen inmutable,
   la resolución de dependencias, la revisión de origen y las evidencias del protocolo.
1. Aprovisiona PostgreSQL Flexible Server mediante conectividad privada y TLS,
   habilita una versión aprobada de la extensión pgvector y separa las identidades de aprovisionamiento,
   ingesta y solo lectura en tiempo de ejecución.
1. Configura la identidad administrada para acceder a Azure OpenAI y referencias a secretos para
   las credenciales restantes. No almacenes cadenas de conexión en el control de código fuente.
1. Configura el receptor/puerto de destino de Container Apps, la política de ingreso explícita,
   los tiempos de espera de las solicitudes, los límites de recursos y los metadatos del servidor de autorización.
1. Implementa en un entorno de ensayo restringido y ejecuta pruebas de protocolo, token,
   Origin/Host, aislamiento de inquilinos, cancelación y fallos de dependencias.
1. Promueve solo después de que se superen esas comprobaciones; conserva la imagen/configuración anterior
   para la reversión. Elimina los recursos del ejercicio que no se usen mediante el proceso aprobado.

Estas son tareas guiadas por operadores, no comandos de aprovisionamiento ejecutados ni una
plantilla de infraestructura lista para producción. Las pruebas predeterminadas del laboratorio no crean
ningún recurso de Azure ni implementación facturable.

## Limitar el escalado y la disponibilidad

Calcula las conexiones potenciales totales como **cantidad de réplicas por máximo del grupo de conexiones**,
dejando margen para administración, migraciones e ingesta. Escala según
el trabajo simultáneo medido, la espera del grupo, la latencia y la cuota del proveedor, no solo según
el recuento de CPU. Evita tormentas de reintentos tras una limitación del proveedor o una conmutación por error de la base de datos.

Habilita la alta disponibilidad (HA) de PostgreSQL requerida por la organización,
la recuperación a un momento dado,
la ventana de mantenimiento y la retención de copias de seguridad. Prueba la restauración y la conmutación por error en
el nivel de servicio real; la disponibilidad de HA no garantiza la corrección de la aplicación.
Las transacciones de solo lectura de la aplicación también necesitan políticas seguras de reintento y
cancelación.

## Definir una canalización de implementación

Usa CI para instalar/probar la aplicación, analizar SQL/configuración, compilar y analizar la
imagen, y publicar un artefacto inmutable. Mantén la implementación en una etapa protegida
con aprobación explícita del entorno, identidad con permisos limitados y criterios de reversión.
No proporciones secretos protegidos a trabajos que ejecuten código no confiable.

Tras la implementación, supervisa la tasa de errores de las herramientas, la latencia p95, la espera del grupo de conexiones de la base de datos,
la limitación del proveedor y las denegaciones de aislamiento del almacén. Verifica de nuevo la revisión del protocolo
en el ingreso real; una prueba local del SDK no demuestra el comportamiento de la puerta de enlace.

## Ejercicio

Escribe un registro de aceptación para una implementación de ensayo: revisión de origen, resumen
de la imagen, configuración del servicio, emisor/audiencia/ámbitos de autenticación, rol de la base de datos, límites de réplicas
y conexiones, pruebas negativas ejecutadas, evidencia de restauración y responsable de la reversión.
No describas la implementación como lista para producción hasta que se hayan completado
las comprobaciones requeridas.

Comprueba tu comprensión: la imagen proporcionada usa stdio y no tiene un
receptor HTTP. Un ingreso público por sí solo no puede convertirla en un servidor MCP autenticado.

## Optativa: ejecuta la misma llamada en dos réplicas reales

[Ejecuta la misma llamada en dos réplicas reales](two-replicas/README.md) (45-60 min)
inicia dos procesos de servidor independientes detrás de un proxy round-robin con un
almacén compartido. Reciclas una réplica a mitad de la secuencia, reintentas de forma segura con una
clave de operación, sigues un único seguimiento W3C en ambas réplicas y conviertes los recuentos
medidos en datos de costos. La plantilla de Azure Container Apps es opcional y
tiene un presupuesto máximo; las comprobaciones evaluadas se ejecutan localmente.

## Lo que aprendiste

El empaquetado, la prestación de servicios de red, la autenticación y las operaciones en la nube son tareas
diferentes. [Anterior: integración con VS Code](../09-VS-Code/README.md) |
[Siguiente: supervisión](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->