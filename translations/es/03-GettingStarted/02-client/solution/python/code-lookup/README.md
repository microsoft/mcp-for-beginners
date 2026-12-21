# Ejercicio opcional: búsqueda local de código por stdio

Esta lección tiene como objetivo [especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa CPython **3.13.17** y **mcp==2.3.0**, como en la
[configuración del cliente de Python](../README.md). También necesitarás Git.

Crea un repositorio Git desechable, selecciónalo explícitamente y usa un cliente MCP
para descubrir y llamar a una herramienta local de búsqueda. No se necesita ninguna cuenta en la nube.
Después de instalar la dependencia fijada, el ejercicio no requiere acceso a la red.

## Prepara un repositorio desechable

Desde este directorio, elige una **nueva y vacía** carpeta. Estos ejemplos crean una
carpeta llamada `lookup-fixture` dentro del directorio temporal del sistema y copian
solo el ejemplo incluido en ella. Si esa ruta ya existe, elige otra.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS o Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

El cliente inicia `server.py` con el directorio seleccionado, envía una solicitud real de
`server/discover`, enumera `find_symbol`y lo llama para `parse_config`. El
resultado identifica su definición en la línea 1 y una llamada en la línea 6 dentro de
`load_config`. Prueba a editar el repositorio desechable `example.py` y vuelve a ejecutar el cliente.
Cuando termines, elimina solo la carpeta desechable que creaste.

## Comprende los límites

- Elegir una carpeta no es crear un entorno aislado. El proceso del servidor tiene los permisos del sistema operativo del usuario que lo inició.
  Usa una carpeta desechable,
  inspecciona cualquier servidor antes de ejecutarlo y aplica aislamiento a nivel del sistema operativo si es necesario.
- Este fixture lee solo `example.py` y no crea un índice ni caché.
  Otros servidores locales de búsqueda de código pueden escribir índices o cachés. `git init`
  por sí mismo escribe un `.git` directorio.
- Este cliente no se conecta a un modelo. Un cliente conectado a un modelo puede enviar
  las líneas de código fuente devueltas a su proveedor. Revisa los datos y los permisos antes de
  habilitar dicha integración; no envíes secretos.
- La herramienta analiza la sintaxis de Python sin ejecutar el archivo. Informa de llamadas directas por nombre, no de un grafo de llamadas completo o verificado: alias, métodos,
  llamadas dinámicas, importaciones y comportamiento en tiempo de ejecución requieren un análisis aparte.
  Las llamadas en decoradores y valores predeterminados de funciones se atribuyen a la función contenedora
  o al ámbito del módulo si no hay ninguna. Lee como máximo 64 KiB
  y rechaza los enlaces simbólicos a
  Ejecuta las `example.py`.

pruebas compartidas de Python del Módulo 03 [para probar el descubrimiento, las llamadas y el manejo de errores. Como ejemplo comunitario,](../../../../tests/python/README.md)
Sem
[es un servidor de búsqueda de código de código abierto](https://github.com/Ataraxy-Labs/sem) que aplica ideas relacionadas a repositorios reales. No es obligatorio ni está
avalado por este ejercicio.
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->