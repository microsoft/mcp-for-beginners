# Aprende sobre las claims de JWT firmadas en TypeScript

Esta lección está basada en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este ejercicio local firma y verifica un JSON Web Token (JWT) usando un secreto
didáctico fijo. No inicia un servidor MCP ni implementa OAuth. No uses el secreto
ni los tokens generados para autenticación real.

## Qué aprenderás

Firmar un JWT e inspeccionar las claims que devuelve la verificación.

## Requisitos previos

Usa Node.js 26.14.0 LTS y revisa primero la
[lección sobre autenticación](../../../README.md). Desde este directorio,
instala las dependencias fijadas:

```sh
npm ci
```

## Ejecutar el código

```sh
npm run build
```

```sh
npm start
```

El resultado contiene un token generado y las claims decodificadas. Las horas de
emisión y expiración varían. Si la verificación falla, revisa el error que muestra
el programa; no compartas credenciales ni tokens reales al pedir ayuda.

## Conceptos

Un JWT contiene claims, como un sujeto y una fecha de expiración. Su firma ayuda a
detectar cambios en esas claims; firmar un token no implementa el inicio de sesión OAuth.

## Comprueba lo que has aprendido

¿Deberías usar el secreto fijo de este laboratorio para autenticación real? No. Es
solo un valor didáctico.

## Resumen

El ejemplo firma y verifica un token didáctico con un secreto compartido.

## Qué sigue

Explora la [solución de autorización JWT local](../../../solution/typescript/README.md),
que usa un secreto generado y comprueba el ámbito de autorización.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->