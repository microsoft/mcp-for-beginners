# Núcleo sin estado con .NET

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprende el descubrimiento real, los metadatos por solicitud, los identificadores explícitos y la
autorización entre réplicas. Lee la [lección y la advertencia sobre identidades solo locales](../../README.md)
antes de ejecutar el modo HTTP.

## Requisitos previos y configuración

Usa .NET SDK 10.0.404 y Python 3.13.17 para el ejecutor de pruebas de la biblioteca estándar.
En este directorio:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` y `ModelContextProtocol.AspNetCore` están fijados en
2.4.1, con destino `net10.0`. La versión mínima compatible del SDK es 2.0.0; este ejemplo usa
el destino más reciente del repositorio. La compilación trata las advertencias como errores.

## Ejecutar

```powershell
dotnet run --no-build -- --client
```

Se esperan `Discovered 2026-07-28`, ambos nombres de herramientas y un resultado que contenga `guide`.
El cliente fija la revisión y realiza un descubrimiento real sin recurrir a alternativas heredadas.

Para HTTP, mantén este servidor en ejecución:

```powershell
dotnet run --no-build -- --http
```

En otra terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Se espera un resultado JSON que contenga `guide`. Las pruebas verifican que la creación y
la continuación usen réplicas diferentes. Detén el servidor con Ctrl+C.

## Verificar

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Se esperan cinco pruebas aprobadas y dos herramientas enumeradas. Las pruebas inician y detienen sus
propios servidores. La procedencia de la API y los límites de la evidencia se describen en la [lección](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->