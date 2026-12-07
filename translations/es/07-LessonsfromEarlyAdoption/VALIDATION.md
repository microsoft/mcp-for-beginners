# Evidencia de validación del módulo 07

**Verificado:** 2026-12-03. **Alcance:** fuente en inglés y el nuevo ejemplo local de Python
solo en `07-LessonsfromEarlyAdoption`. Este registro no certifica
otros módulos, copias traducidas, servidores externos ni implementaciones en producción.

## Resultado

El servidor y el cliente de reemplazo en Python se ejecutan con el paquete oficial
`mcp==2.3.0`. **Se aprobaron nueve pruebas de integración** después de restaurar las
dependencias directas fijadas en un entorno nuevo. Ejercitan subprocesos stdio reales y
solicitudes modernas sin procesar, no un SDK simulado.

Los tres escenarios empresariales son ilustrativos. Los resultados de clientes
afirmados anteriormente y las garantías de cumplimiento no estaban respaldados por evidencia en los
artículos y se eliminaron. Los resultados reales de los clientes siguen **SIN VERIFICAR**.

## Evidencia de hallazgos y reemplazos

Los enlaces a la fuente original que aparecen a continuación están fijados a la línea base revisada,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, no a una rama que cambie.

| Hallazgo | Evidencia original | Resolución y evidencia |
| --- | --- | --- |
| 07-01: Adoptantes y resultados numéricos sin fuentes | [Resultado de soporte](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) afirma una reducción de costos del 30 % y una mejora de consistencia del 45 %; [resultado financiero](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) afirma implementaciones un 40 % más rápidas. Ningún estudio, atribución a clientes, conjunto de datos ni método de medición acompaña esas cifras. | **SIN VERIFICAR**, no son resultados medidos. [README.md](README.md) ahora identifica los escenarios inventados, conserva sus aprendizajes del dominio y especifica cómo podrían medirse los resultados. No se afirman cifras de rendimiento sustitutivas. |
| 07-02: El fragmento de Python no es un ejemplo ejecutable del SDK oficial | [Las importaciones y los controladores originales](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) usan `modelcontextprotocol.create_server`, `ServerConfig` y controladores de aplicación no definidos. En el entorno limpio del SDK oficial, `find_spec("modelcontextprotocol")` devolvió `None`; `mcp.server.mcpserver.MCPServer` se importó correctamente. | Se reemplazó por [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) y [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), basados en el [ejemplo oficial de registro](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), además de pruebas stdio reales. |
| 07-03: El fragmento de atención médica y la garantía de cumplimiento carecen de una base ejecutable | [El fragmento original de C#](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) usa `MCPHostClient`, `EncryptionLevel.Medical` y `HIPAACompliantAuthProvider` sin una implementación de paquete/proyecto y luego afirma el cumplimiento total de HIPAA. | Se reemplazó por una herramienta de referencia sintética de atención médica que se ejecutó. La utilidad clínica y el cumplimiento siguen **SIN VERIFICAR**; no se realizó ninguna evaluación clínica ni legal. No se afirma que el fragmento eliminado se haya compilado. |
| 07-04: El fragmento de finanzas carece de una implementación ejecutable | [El fragmento original de Java](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) hace referencia a `org.mcp`, `SOCCompliantAccessControl` y proveedores específicos de la aplicación sin código fuente ni manifiesto de compilación. | Se reemplazó por aritmética decimal acotada a través de MCP. Las pruebas cubren un resultado conocido, probabilidades de cero y total con recuperación, exposición máxima, redondeo de medio céntimo y entrada no válida. La compilación de Java del fragmento antiguo está **SIN VERIFICAR**; no existía un proyecto Java completo en este módulo. |
| 07-05: Los ejemplos reconstruidos de Playwright y Azure no son implementaciones ejecutables del editor | [El código original del navegador](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) usa `createServer` de `modelcontextprotocol`; [la sección de Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) presenta alojamiento administrado y un recurso personalizado `mcp.microsoft.com/v1` sin implementación. | Se reemplazaron por enlaces a fuentes del editor y límites de experimentación concretos. La [fuente de Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) identifica su paquete real. La [fuente de Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) distingue las herramientas del servicio del alojamiento remoto. No se ejecutó ninguna de las dos implementaciones externas. |
| 07-06: Las instrucciones de configuración incluyen paquetes que no coinciden y orientación obsoleta sobre el host | [La guía original del proveedor](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) dirige la configuración de VS Code a `settings.json`; las líneas 278, 319 y 338 incluyen nombres de paquetes antiguos de MarkItDown, Playwright y Dev Box. | [La guía revisada](microsoft-mcp-servers.md) enlaza a la orientación actual del host y a la evidencia fijada del editor. Las identidades documentadas correctas son Python `markitdown-mcp`, npm `@playwright/mcp` y `@microsoft/devbox-mcp`, tal como aparece en el directorio. La instalación sigue **SIN VERIFICAR**; se eliminaron los comandos de un solo clic sin versión fijada en lugar de sustituirlos silenciosamente. |
| 07-07: El comando antiguo de Foundry no es orientación para el servicio actual | [La configuración original de Foundry](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) instala la implementación experimental basada en Git. | El [aviso del editor](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) marca explícitamente esa información como obsoleta y dirige a una versión preliminar remota. La guía ahora conserva esa distinción. La disponibilidad de la versión preliminar y la compatibilidad con el protocolo siguen **SIN VERIFICAR**. |
| 07-08: Las descripciones de servidores externos exageran la compatibilidad y los resultados | [La descripción general original](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) afirma un impacto en el mundo real sin mediciones; [la anécdota del navegador](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) afirma que una prueba generada se aprobó en su primera ejecución sin un artefacto ejecutable. | Cada integración externa ahora tiene un límite explícito de protocolo/ejecución **SIN VERIFICAR**. Las descripciones de las fuentes no son resultados de descubrimiento, certificaciones de seguridad ni evidencia de productividad medida. Se eliminaron la atribución no disponible al blog de SQL y las anécdotas sin respaldo. |

Estos son hallazgos sobre la documentación y la reproducibilidad de ejemplos. Este registro
no publica información privada sobre vulnerabilidades ni afirma que se haya realizado una
evaluación de seguridad exhaustiva.

## Fuentes y comprobaciones de versiones

La [URL de la especificación más reciente](https://modelcontextprotocol.io/specification/latest)
redirigió a `2026-07-28.md` durante esta revisión. El
[registro de cambios con versiones](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
define las solicitudes sin estado, el descubrimiento, los metadatos de resultados, los campos de caché y
los cambios en los códigos de error que usan las pruebas.

La etiqueta `v2.3.0` del SDK oficial de Python se resolvió mediante la API de referencias Git de GitHub
al commit `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
El paquete instalado informó la versión `2.3.0`. Los enlaces a las fuentes de registro, mensajes,
descubrimiento y adopción están en el [README del ejemplo](samples/python/README.md).
Los datos de prueba del dominio y la fórmula son código didáctico original.

Las descripciones de capacidades externas se comprobaron con estas fuentes de los editores:

| Repositorio del editor | Revisión consultada | Fuente |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Directorio](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) y [README de Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README de MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Aviso de obsolescencia](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Las descripciones de Dev Box, SQL y Microsoft 365 Agents Toolkit se atribuyen
al directorio de Microsoft, no a un examen de sus implementaciones.
No se afirma haber ejecutado ninguna de las diez integraciones externas.

## Reproducir las comprobaciones locales

Desde la raíz del repositorio en PowerShell:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

En la ejecución registrada, el entorno virtual se ubicó en el almacenamiento de artefactos
de la sesión, en lugar de confirmarse en el repositorio. Los comandos usaron el
ejecutable absoluto de Python de ese entorno; la versión con ruta relativa anterior es
el flujo de trabajo equivalente para los colaboradores.

| Comprobación | Resultado observado |
| --- | --- |
| Entorno de ejecución | Windows x64, CPython `3.13.17` |
| Restauración de dependencias en un entorno nuevo | Código de salida 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Código de salida 0; `No broken requirements found.` |
| Compilación de Python | Código de salida 0 |
| Pytest | Código de salida 0; `9 passed` |
| Cliente documentado | Código de salida 0; campos observados a continuación |
| Lint de Markdown | Código de salida 0; CLI `0.24.2`, motor `0.42.2` |

Campos observados del cliente (extracto, no el resultado completo):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Las [pruebas de integración](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) establecen:

- Descubrimiento real desde el servidor con el almacenamiento en caché desactivado, seguido de
  comprobaciones de capacidades tipadas, herramientas, recursos y mensajes.
- Ambos temas de soporte y los marcadores de revisión humana, el conjunto fijo de datos de atención médica
  y el resultado de pérdida esperada `"12.00"`.
- Cinco casos límite financieros, incluidos límites de pérdida cero/total, exposición máxima
  y comportamiento de redondeo al alza en la mitad de un céntimo.
- Errores explícitos para argumentos de datos de prueba desconocidos/ausentes y catorce valores financieros
  no válidos, incluidos los no finitos, negativos, fuera de rango,
  con precisión excesiva, de tipo incorrecto, en notación científica y con salto de línea final.
- `-32602` de JSON-RPC para recursos ausentes.
- El cliente documentado completo como proceso independiente.
- Descubrimiento y listados stdio sin procesar **sin inicialización**, campos requeridos de resultado
  y caché, metadatos de identidad del servidor y `-32022` de versión no compatible.

Las solicitudes sin procesar son independientes de la serialización del cliente de alto nivel.
Esto no constituye una prueba exhaustiva de conformidad con el protocolo.

## Comprobación independiente con la CLI de Inspector

El 2026-12-03, la CLI oficial de Inspector informó la versión `2.17.0` y
enumeró y llamó correctamente las herramientas del nuevo servidor en modo **moderno**.
Se verificó la copia de trabajo de solo lectura del código fuente en
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js informó `v26.14.0`. Esto es evidencia de esa **CLI compilada desde el código fuente**,
no del paquete npm publicado, la interfaz de usuario del navegador ni una auditoría del árbol de Inspector.

Ambas invocaciones finalizaron con código cero. `tools/list` devolvió tres herramientas:
`lookup_support_article`, `get_training_case` y `estimate_demo_expected_loss`.
Al llamar a `estimate_demo_expected_loss` se devolvió `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true` y `formula_version="demo-el-v1"`.

Los comandos siguientes usan el mismo entorno de Python que el anterior. Establece `$node` en el
ejecutable de Node, `$inspector` en la
compilación desde el código fuente de `clients\cli\build\index.js` y `$artifacts` en un directorio privado de trabajo temporal
existente que contenga `inspector-client.json` con `{}`. La configuración y el estado permanecen
en ese directorio temporal, no en la configuración de Inspector de otro usuario.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` conserva las entradas decimales como cadenas en lugar de depender de
la coerción de clave/valor. Cada comando inicia su propio proceso de servidor stdio.
La ejecución registrada guardó los archivos JSON completos de resultados, junto con los archivos correspondientes
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log` y
`module07-inspector-loss.stderr.log`, en el almacenamiento de artefactos de la sesión. Los resultados analizados
se comprobaron para confirmar que hubiera exactamente tres herramientas y un resultado sintético correcto
de pérdida esperada de `"12.00"`.

Esto añade evidencia de otro cliente únicamente para el servidor local. No verifica
integraciones externas, HTTP, flujos de trabajo de la interfaz de usuario ni la conformidad completa con el protocolo.

## Limitaciones y validación continua

**SIN VERIFICAR:** transporte y encabezados HTTP, OAuth/autorización remotos, implementación
en la nube, flujos de trabajo del navegador, integraciones de EHR/bases de datos, llamadas a proveedores,
eficacia clínica, validez de los modelos de riesgo, cumplimiento, revisiones de servidores externos,
ejecución en sistemas que no sean Windows y versiones de ejecución distintas de CPython
`3.13.17`. Nada de esto era necesario para las pruebas de datos locales ni se ejercitó en ellas.

Las dependencias tienen versiones directas fijadas, no un archivo de bloqueo transitivo completo.
La disponibilidad futura de paquetes y las futuras restauraciones en entornos limpios requerirán nuevas pruebas.
Superar estas comprobaciones no demuestra la vigencia ni la seguridad futuras.

El contrato de validación consta de `requirements-test.txt`, el comando pytest
anterior y el comando del cliente documentado. Se proporcionó al
responsable coordinador de CI raíz; este cambio limitado al módulo no edita los flujos de trabajo raíz
ni afirma que se hayan ejecutado.

Cambios en inglés que requieren una retraducción automatizada normal:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md` y
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
No se modificaron archivos bajo `translations/` ni `translated_images/`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->