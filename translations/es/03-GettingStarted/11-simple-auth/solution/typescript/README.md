# Autorización JWT local

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ejecuta un servidor local que comprueba un token didáctico firmado y su ámbito.

## Lo que aprenderás

Genera un token, llama a una herramienta protegida y explora un ámbito rechazado.

## Requisitos previos

Usa Node.js 26.14.0 LTS. Este ejercicio local con HS256 enseña la validación de tokens y
la comprobación de ámbitos, no OAuth para producción. No lo expongas públicamente ni reutilices sus
tokens didácticos.
Revisa primero la [lección sobre autenticación](../../README.md).

## Configuración y ejecución

Desde este directorio, instala las dependencias y compila:

```sh
npm ci
npm run build
```

Genera un secreto de firma en PowerShell y, luego, un token de corta duración:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

El generador guarda el token en el archivo ignorado `.env.token` sin
imprimirlo ni cambiar `.env`. Generar otro token reemplaza `.env.token`.
No compartas el token ni confirmes el archivo en el repositorio. Restringe el acceso al archivo mediante
los permisos de tu sistema operativo. El token caduca al cabo de una hora.
En sistemas POSIX, el generador establece permisos solo para el propietario antes de escribir,
incluso al reemplazar un archivo existente. En Windows, configura tú mismo la ACL del archivo;
los bits de modo POSIX no proporcionan protección mediante ACL de Windows.
En otra terminal de este directorio, ejecuta `npm run client`. El cliente lee
este token y fija `2026-07-28`;
el servidor verifica HS256, la caducidad, el emisor, la audiencia, el usuario y el ámbito `User.Read`
en cada solicitud. Establece el mismo `JWT_SECRET` al reiniciar el servidor.

El servidor se enlaza a `127.0.0.1:8000/mcp`, rechaza valores no confiables de Host/Origin
y no mantiene transportes de sesión. `process-files` recibe su lista de archivos
explícitamente, en lugar de guardar un estado oculto por sesión. El cliente
informa `Files processed: 3`: el ejemplo cuenta los nombres proporcionados; no
lee esos archivos. En `src/server.ts`, cambia el ámbito requerido de `User.Read`
a `User.Write`, vuelve a compilar y reinicia para observar un `403`. Restablece el ámbito original
y vuelve a compilar al terminar.

## Conceptos

Un JSON Web Token (JWT) contiene claims, como su emisor y audiencia.
HS256 firma el token mediante un secreto compartido; un ámbito identifica un permiso.
Este ejercicio local no es un servidor de autorización OAuth.

## Solución de problemas

Si el cliente o el script de comprobación del token informa `Run npm run generate first`,
ejecuta `npm run generate` desde este directorio para crear `.env.token` y vuelve a intentarlo.

Si el cliente recibe `401`, genera un token nuevo con el mismo `JWT_SECRET`
que usa el servidor en ejecución. Si se rechaza la conexión, comprueba que el servidor
esté en ejecución.

## Ejecutar las pruebas de regresión

Ejecuta `npm test` desde este directorio para las regresiones de generación de tokens y de archivos de tokens.
La suite compartida de validación de JavaScript también ejecuta estas pruebas.
La prueba de permisos POSIX se omite en Windows y no valida las ACL de Windows.

## Comprueba lo que has aprendido

¿Una firma válida por sí sola concede acceso? No. Este servidor también comprueba
los claims del token y el ámbito requerido.

## Resumen

El servidor comprueba la firma del token, sus claims y el ámbito requerido.

## Qué sigue

Continúa con [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->