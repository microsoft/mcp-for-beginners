# Autenticación local con token bearer

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ejecuta un servidor local protegido por una credencial bearer.

## Qué aprenderás

Envía un token didáctico con una solicitud y observa el rechazo de un token no válido.

## Requisitos previos

Usa Node.js 26.14.0 LTS. Esta es una credencial didáctica local, no un servidor de
autorización OAuth ni un diseño de autenticación para producción. Las implementaciones
remotas requieren HTTPS y el flujo de autorización de la especificación.
Primero, revisa la [lección de autenticación](../../../README.md).

## Configuración y ejecución

Desde este directorio, instala las dependencias y compila el ejemplo:

```sh
npm ci
npm run build
```

En PowerShell, genera un token didáctico aleatorio e inicia el servidor:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Copia el token que se muestra y mantenlo privado; no lo guardes en el repositorio ni compartas la salida de la terminal.
En una segunda terminal de PowerShell en este directorio, establece
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` y ejecuta
`npm run client`.
El cliente fijado descubre el servidor y llama a `get-current-time`.
La salida enumera esa herramienta e incluye la hora UTC actual; la hora varía.
El servidor solo se enlaza a `127.0.0.1:8000`, comprueba Host y Origin y valida
la credencial bearer en cada solicitud. No crea una sesión MCP.

Cambia el valor de entorno del cliente para verificar `401 Unauthorized`. También se rechazan las
credenciales que faltan y las que no tienen el prefijo `Bearer`.

## Conceptos

Una credencial bearer concede acceso a quien la presente. Mantenla privada.
Este ejemplo compara un token local; no emite ni valida tokens OAuth.

## Solución de problemas

Si el cliente no puede conectarse, comprueba que el servidor siga en ejecución, que ambas
terminales usen el mismo token y que ningún otro proceso esté ocupando el puerto 8000.

## Comprueba lo que has aprendido

¿El token didáctico es una implementación de OAuth para producción? No. Este ejemplo
usa una credencial bearer local y no implementa un servidor de autorización.

## Resumen

El cliente envía un token didáctico local con cada solicitud al servidor.

## Qué sigue

Continúa con la [solución de autenticación](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->