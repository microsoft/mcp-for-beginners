# Entrada de ida y vuelta múltiple con .NET

Esta lección está dirigida a la [especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprende `InputRequiredException`, estado protegido con límite de tiempo y un
manejador de elicitación del SDK que solicita una decisión real del usuario. Lee los
[límites de identidad y repetición](../../README.md#protect-continuation-state).

## Requisitos previos y configuración

Usa .NET SDK 10.0.404 y Python 3.13.17 para el ejecutor de pruebas de la biblioteca estándar.
En este directorio:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` y `ModelContextProtocol.AspNetCore` están fijados en
2.4.1, con destino a `net10.0`. La versión mínima compatible del SDK es 2.0.0; este ejemplo usa
el destino más reciente del repositorio. La compilación trata las advertencias como errores.

## Ejecución

```powershell
dotnet run --no-build -- --client
```

Espera `input_required: original request has ended`. Escribe `brief` cuando
se te solicite; después, espera `complete: brief note about MCP`. Repite con `decline`
o `cancel`; no esperes ninguna nota. El SDK repite el estado e intenta de nuevo solo después de que el
manejador devuelve la decisión del usuario.

Para HTTP, mantén este servidor en ejecución:

```powershell
dotnet run --no-build -- --http
```

En otra terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

La interacción es la misma. Detén el servidor con Ctrl+C.

## Verificación

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Espera cinco pruebas aprobadas y la herramienta `preview_note`. Las pruebas inician y detienen
sus propios servidores. Inspector comprueba la detección; las pruebas del cliente del SDK ejercitan
el ciclo de ida y vuelta completo. Consulta [las fuentes de la API y las evidencias](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->