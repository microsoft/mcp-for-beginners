# Solución de base de datos y recuperación para comercios minoristas

Esta lección se basa en [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa **CPython 3.13.17**, **mcp 2.3.0**, y el **Inspector 2.18.0 opcional**.
Esta es la aplicación compartida que se puede ejecutar para
[los 13 laboratorios del módulo 11](../README.md). Comienza con la
[introducción](../00-Introduction/README.md), y luego usa esta guía para la configuración.
Los laboratorios duran entre 45 y 90 minutos cada uno, sin incluir la configuración, las descargas ni el aprovisionamiento.

## Lo que crearás

La aplicación ofrece herramientas de solo lectura para consultar el estado, el esquema, los resúmenes de ventas, la búsqueda semántica/híbrida
y las recomendaciones. El servidor usa el enrutador oficial `MCPServer`.
Los clientes realizan la detección explícitamente con `mode="2026-07-28"`. Si no se selecciona una tienda,
se usa una solicitud de varios viajes de ida y vuelta (MRTR): el servidor solicita datos y el cliente
vuelve a intentarlo con la respuesta. Las pruebas inspeccionan los resultados completados y los que requieren datos
en el flujo stdio real.

En producción se usan PostgreSQL/pgvector y Azure OpenAI en Microsoft Foundry.
Las pruebas reemplazan únicamente esos límites externos mediante la inyección en el constructor.
No hay un selector de simulación en producción, un respaldo de vectores ficticios, una herramienta de SQL arbitrario
ni un receptor HTTP sin autenticación.

## Ejecutar sin servicios externos

Desde la raíz del repositorio en PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Confirma que Python indique `3.13.17`. En macOS/Linux, sustituye
`.venv/bin/python` y usa la sintaxis correspondiente al shell.

Los requisitos de prueba incluyen los requisitos de ejecución. Todas las versiones directas
de ejecución están fijadas en [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Los requisitos de prueba
también instalan un analizador de PostgreSQL para verificar la sintaxis SQL. No se necesita iniciar sesión en la nube,
ni una base de datos, un demonio de Docker, un servicio de pago o un host de escritorio.

Si `TEST_DATABASE_URL` no está presente, se omite explícitamente una prueba de base de datos activa. Una
ejecución sin conexión satisfactoria no tiene pruebas fallidas; la omisión no verifica RLS.
Los dobles de prueba sin conexión son código exclusivo de pruebas en `tests/fakes.py` y
`tests/stdio_server.py`; no los inicies como servidor de producción.

## Configurar la aplicación real

Revisa [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Cópialo localmente si te resulta útil, pero ten en cuenta que
Python no carga `.env` automáticamente. Proporciona los valores mediante tu shell
o el host. Nunca confirmes cadenas de conexión ni tokens con valores reales.

| Configuración | Significado |
| --- | --- |
| `DATABASE_URL` | DSN de PostgreSQL asyncpg restringido y protegido con contraseña; no es un inicio de sesión de aprovisionamiento ni de superusuario |
| `ALLOWED_STORES` | ID de tiendas separados por comas y seleccionados por el operador local de confianza; por ejemplo, `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Opcional hasta que se realicen búsquedas o ingestas: punto de conexión de recursos HTTPS sin una ruta de proyecto |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Nombre de tu implementación de embeddings compatible |
| `EMBEDDING_DIMENSIONS` | `1536`, que coincide con el esquema y el adaptador |
| `INGEST_DATABASE_URL` | DSN de ingesta exclusivo del operador; nunca se proporciona a un host MCP |
| `TEST_DATABASE_URL` | Base de datos descartable con datos precargados y participación voluntaria, usando el inicio de sesión de ejecución restringido |

Este es un **límite de confianza de stdio local**. No aceptes `ALLOWED_STORES` de
quienes llaman a las herramientas, de los metadatos del cliente ni de encabezados HTTP no verificados. Para ofrecer el servicio de forma remota o a varios usuarios,
completa [el diseño de autorización adicional](../02-Security/README.md)
antes de exponer un receptor.

## Aprovisionar PostgreSQL

Usa una base de datos descartable, nueva y dedicada, con pgvector disponible y una configuración adecuada
de contraseña/TLS/red. Como operador de aprovisionamiento, aplica
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) una vez y luego [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Sigue [el laboratorio de bases de datos](../04-Database/README.md) para configurar los roles y las contraseñas.

El esquema crea un rol `mcp_reader` de solo SELECT y fuerza RLS en todas las tablas
de inquilinos. Asigna a la aplicación un inicio de sesión independiente que no sea propietario y que herede este rol. Nunca
le concedas privilegios de superusuario, `BYPASSRLS`, permisos de escritura ni la creación arbitraria de esquemas.
El inicio se niega ante roles con omisiones evidentes; aun así, el operador debe revisar
las concesiones y la propiedad de la base de datos, y verificarlo en un entorno real.

Los datos precargados son sintéticos y tienen totales conocidos: los ingresos por chaquetas impermeables de Seattle son
`"160.00"` por dos unidades; los ingresos por guantes de jardinería de Redmond son `"36.00"` por tres.
El script de datos iniciales no inventa embeddings.

## Ejecutar con dependencias reales

Una vez proporcionados `DATABASE_URL` y `ALLOWED_STORES=seattle`, ejecuta:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Introduce el DSN completo de ejecución en el indicador enmascarado; por ejemplo,
`postgresql://zava_app:<password>@<host>:5432/zava_lab` con tu contraseña y host
reales. Codifica en porcentaje los caracteres reservados de la contraseña según
lo requieran los URI de conexión de PostgreSQL. No pegues credenciales en un archivo bajo control de versiones
ni en una incidencia.
La variable de entorno resultante puede ser leída por este proceso y sus
procesos secundarios; usa un terminal de confianza y bórrala cuando termines con
`Remove-Item Env:DATABASE_URL`.

El cliente usa Python de este entorno para iniciar `server.py`, realiza explícitamente
la detección y solicita el informe de ventas de Seattle. El comando del host para el propio
servidor es `python server.py` usando este entorno virtual.
Espera la entrada stdio de MCP; no es una URL de navegador.

Solo la búsqueda y la ingesta requieren la configuración de Foundry. Usa
[el laboratorio de búsqueda](../07-Semantic-Search/README.md) para conceder acceso a la identidad independiente
del proveedor, generar vectores reales con `python ingest.py` y comparar
los resultados semánticos, híbridos y de recomendaciones. Si cambias de modelo, debes volver a ingerir los datos
con un modelo compatible, en lugar de mezclar espacios vectoriales.

## Verificar el aislamiento de PostgreSQL real

Configura `TEST_DATABASE_URL` con el inicio de sesión de ejecución restringido para la base de datos dedicada
ya preparada con datos iniciales. Luego ejecuta desde `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Primero, configura `DATABASE_URL` con el indicador enmascarado anterior. La prueba en vivo necesita
permiso para acceder a ambas tiendas precargadas, así que usa el inicio de sesión restringido de la base de datos
del laboratorio 04, no el inicio de sesión de aprovisionamiento. Borra ambas variables de entorno cuando
hayas terminado los ejercicios en vivo.

La prueba no aprovisiona ni elimina bases de datos, no crea roles ni implementa nada.
Comprueba la denegación real de RLS sin contexto, ambas tiendas en una conexión reutilizada,
las operaciones simultáneas, la limpieza tras la reversión y la denegación de escrituras. Sin el DSN,
pytest omite estas comprobaciones; los mocks no demuestran el comportamiento real de RLS.

## Lo que aprendiste

Una aplicación coherente puede enseñar enrutamiento de protocolos, acceso seguro a bases de datos, recuperación
y límites operativos sin duplicar fragmentos incompletos.
Vuelve al [mapa de lecciones](../README.md) o empieza con la
[introducción](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->