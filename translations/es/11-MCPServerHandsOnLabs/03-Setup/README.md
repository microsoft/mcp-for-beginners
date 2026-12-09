# Configuración del entorno

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0** y, de forma opcional, Inspector **2.17.0**.
La [configuración de la solución](../solution/README.md) es la guía de ejecución de referencia.
Dedica entre 45 y 90 minutos al laboratorio, sin contar las descargas ni la provisión en la nube.
Lee primero la [seguridad](../02-Security/README.md) y asegúrate de tener Python, Git y un
editor disponibles. Una base de datos y Azure son opcionales para el ejercicio sin conexión.

## Objetivos de aprendizaje

- Instalar y configurar herramientas de desarrollo.
- Aprovisionar los recursos de Azure necesarios para los ejercicios opcionales con proveedores.
- Configurar PostgreSQL y contenedores opcionales.
- Validar la conectividad antes de usar MCP.
- Solucionar problemas de configuración y dependencias.
- Comprender la estructura de archivos y el flujo de trabajo de desarrollo.

## Empezar sin conexión

Instala la versión compatible de CPython desde
[Descargas de Python](https://www.python.org/downloads/release/python-31317/).
Usa Git y un editor. Desde la raíz del repositorio, en PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Confirma que el intérprete indique `3.13.17`. El conjunto de pruebas sin conexión usa dependencias
externas exclusivas para pruebas junto con el SDK MCP real. No necesita credenciales de base de datos o de la nube.
Se espera que la prueba RLS en vivo se omita explícitamente si no se dispone de
`TEST_DATABASE_URL`; esa omisión no equivale a superar una prueba RLS.

En macOS/Linux, usa los mismos comandos con `.venv/bin/python` en lugar de la
ruta del ejecutable de Windows y la sintaxis de directorios/entornos de tu shell.
No desactives la verificación de certificados para solucionar un problema de descarga de paquetes.

## Configurar una base de datos real

Usa una base de datos PostgreSQL **desechable y dedicada** con pgvector instalado.
La disponibilidad de versiones de PostgreSQL y pgvector varía según el proveedor y la
instalación. Usa el
[laboratorio de bases de datos](../04-Database/README.md) para crear el esquema, cargar los datos de prueba y
crear un usuario con acceso restringido. La seguridad de la capa de transporte (TLS) protege el tráfico de red
entre la aplicación y el servicio de base de datos.

Copia `.env.example` en `.env` como referencia para tu propia configuración. Python
no carga este archivo automáticamente. Proporciona los valores a través del shell o del
mecanismo de entorno/secretos de tu anfitrión. `.env` se ignora en Git y se excluye del
contexto de compilación del contenedor. Una variable de entorno es un valor con nombre que se proporciona
a un proceso; un nombre de origen de datos (DSN) es una cadena de conexión que identifica la
base de datos y el usuario.

Asigna a `DATABASE_URL` el DSN del usuario restringido de ejecución y configura
`ALLOWED_STORES=seattle` en una configuración de proceso confiable. No pongas contraseñas
en el historial de comandos ni en un archivo bajo seguimiento. En VS Code, usa la configuración basada en indicaciones
de [lab 09](../09-VS-Code/README.md).

## Agregar Microsoft Foundry solo cuando sea necesario

Las herramientas de ventas/esquema/estado no necesitan una implementación de incrustaciones. La búsqueda y
la ingesta sí. Sigue el proceso de aprovisionamiento aprobado por tu organización:

1. Selecciona la suscripción de Azure, la región, el grupo de recursos y el presupuesto previstos.
1. Aprovisiona un recurso de Azure OpenAI en Microsoft Foundry e implementa un
   modelo de incrustaciones que admita las 1536 dimensiones solicitadas por el ejemplo.
1. Concede a la identidad de ejecución/ingesta los privilegios mínimos necesarios, como
   `Cognitive Services OpenAI User`, con ámbito limitado a ese recurso.
1. Asigna a `AZURE_OPENAI_ENDPOINT` el punto de conexión del recurso y
   a `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` **el nombre de tu implementación**.
1. Inicia sesión localmente con la identidad aprobada de la CLI de Azure, o usa una identidad
   administrada en un entorno de Azure aprobado.

El punto de conexión del recurso no es una URL de proyecto de Foundry. No adivines el nombre
de una implementación de modelo, su disponibilidad, los límites de tokens ni el costo basándote en un ejemplo.
Sigue [la guía actual de incrustaciones](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
El aprovisionamiento en la nube y las llamadas facturables son ejercicios opcionales, no forman parte del
comando de prueba predeterminado.

## Flujo de trabajo opcional con contenedores

Usa [el Dockerfile proporcionado](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) como ejercicio local de empaquetado
de stdio. Lee [las restricciones de implementación](../10-Deployment/README.md)
antes de ejecutarlo. No es necesario instalar Docker, habilitar la virtualización ni implementar
infraestructura en la nube para seguir la ruta sin conexión.

## Solucionar problemas capa por capa

| Síntoma | Comprobación |
| --- | --- |
| Error al importar el SDK | Confirma el intérprete seleccionado y `mcp==2.3.0` en ese entorno. |
| Falta una variable de entorno | Proporciona valores confiables para `DATABASE_URL` y `ALLOWED_STORES`; no agregues valores predeterminados permisivos. |
| Falla el acceso a la base de datos | Verifica por separado la contraseña, TLS, la ruta de red, la pertenencia al rol, el esquema y la instalación de pgvector. |
| Informe vacío | Verifica los datos sintéticos de prueba, las fechas y la tienda autorizada. No desactives RLS. |
| Error 401/403 del proveedor | Comprueba la audiencia del token del proveedor y el rol de la identidad con ámbito limitado al recurso. |
| Error 404 del proveedor | Comprueba el punto de conexión del recurso y el nombre real de la implementación. |
| Error de dimensión vectorial | Haz coincidir el esquema, la ingesta, los vectores de consulta y la configuración de la implementación. Vuelve a ingerir los datos después de cambiar de modelo. |
| El anfitrión usa un protocolo antiguo | Actualiza el anfitrión o usa el cliente oficial; no vuelvas a cambiar este ejemplo para usar un protocolo de enlace. |

## Ejercicio

Ejecuta la ruta sin conexión en un entorno virtual nuevo. Registra el intérprete,
la versión del SDK, el resultado del comando y las omisiones explícitas. Después, decide si
aprovisionar servicios externos; mantén esos resultados separados de las pruebas sin conexión.

Comprueba el resultado: pytest debería finalizar sin errores. Si no tienes
`TEST_DATABASE_URL`, la prueba de base de datos en vivo se omite; esa omisión no demuestra
que el aislamiento de PostgreSQL funcione.

## Lo que aprendiste

Una configuración útil comienza con una comprobación local reproducible, no con una implementación en la nube.
[Anterior: seguridad](../02-Security/README.md) |
[Siguiente: diseño de bases de datos](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->