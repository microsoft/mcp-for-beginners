# Aprende sobre las afirmaciones JWT firmadas

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Firma y verifica un token didáctico local sin iniciar un servidor MCP.

## Qué aprenderás

Identifica afirmaciones JWT comunes y explica qué verifica una firma.

## Requisitos previos

Usa CPython **3.13.17** y **PyJWT[crypto]==2.15.1**.
Los ejemplos de MCP relacionados usan **mcp==2.3.0**; este laboratorio de
requisitos previos no sirve un punto de conexión MCP.

## Configuración y ejecución

Desde este directorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

En macOS o Linux, actívalo con `source .venv/bin/activate`.
El programa genera una clave RSA efímera, firma un JWT RS256 de cinco minutos
y verifica la firma, el emisor, la audiencia y el vencimiento antes de imprimir las afirmaciones.
La clave y el token no se guardan en disco.

El resultado es un diccionario de Python que contiene `iss` (emisor), `aud` (audiencia
prevista), `sub` (sujeto), `client_id`, `scope`, `iat` (hora de emisión) y
`exp` (vencimiento). Las horas cambian en cada ejecución.

## Qué aprenderás

Los tokens web JSON (JWT) contienen afirmaciones: declaraciones como quién emitió un token y
para quién está destinado. RS256 es un algoritmo de firma que usa una clave privada
para firmar y una clave pública para verificar. JWKS es un conjunto publicado de claves públicas que
un verificador puede usar para comprobar las firmas.

La firma de JWT demuestra integridad, no un inicio de sesión OAuth ni un servidor de
autorización. La clave generada por el ejemplo es solo para aprender; no uses este laboratorio
para crear tokens para el servidor protegido.
En cambio, el [servidor MCP básico](../../basic/python/README.md) confía en el
JWKS de un emisor externo y requiere un token de acceso vinculado a un recurso.

Ejecuta las [pruebas compartidas de Python](../../../../tests/python/README.md) desde la
raíz del repositorio para probar el laboratorio y los casos de fallo del verificador HTTP real.
Este laboratorio no implementa el inicio de sesión interactivo ni PKCE.

Referencia: [Uso de PyJWT](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Solución de problemas

Si Python no puede importar `jwt` o `cryptography`, activa el entorno virtual
y vuelve a ejecutar `python -m pip install -r requirements.txt` desde este directorio.

## Comprueba lo que has aprendido

¿Firmar un JWT implementa el inicio de sesión OAuth? No. La firma demuestra integridad;
el inicio de sesión y la autorización requieren mecanismos adicionales.

## Resumen

Una firma JWT protege las afirmaciones frente a modificaciones no detectadas; no
implementa el inicio de sesión.

## Qué sigue

Continúa con el [servidor MCP básico](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->