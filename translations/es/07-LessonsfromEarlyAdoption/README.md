# Lecciones de la adopción temprana

[![Video que presenta lecciones de los primeros usuarios de MCP](../../../translated_images/es/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Usa el código fuente versionado de abajo cuando el video muestre una sintaxis antigua del SDK.

MCP estandariza el acceso a herramientas, recursos y prompts. No selecciona un
modelo, no garantiza el cumplimiento de normativas del sector ni hace que las acciones de una herramienta sean seguras por sí mismas.
Este módulo distingue entre **escenarios ilustrativos de aprendizaje** y **proyectos
externos documentados**, y luego convierte los escenarios en una aplicación local ejecutable.

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermedio, con orientación para principiantes. **Duración:** 20–40 minutos
para la lección principal y el ejercicio local, sin contar la configuración ni las descargas. Los
proyectos opcionales llevan más tiempo.

## Antes de empezar

Continúa con el [Módulo 06: Comunidad y contribuciones](../06-CommunityContributions/README.md).
Repasa sus conceptos y asegúrate de saber cómo encajan un host, un cliente, un servidor, una herramienta, un recurso y
un prompt.
Si no te resultan familiares, vuelve a consultar [Conceptos básicos](../01-CoreConcepts/README.md).
El ejercicio local requiere Python y una terminal; sus
[instrucciones de configuración](samples/python/README.md) indican las versiones. No hace falta una cuenta en la nube
ni datos reales de clientes.

En esta lección, un **conjunto de datos de prueba** son datos de prueba fijos; **enrutamiento de modelos** significa
elegir qué proveedor de modelos gestiona una solicitud, y **autorización** significa
comprobar si una identidad tiene permiso para realizar una acción.
Un **SDK** es un kit de desarrollo de software; un **esquema** describe la estructura de
los datos, y un **transporte** lleva mensajes entre un cliente y un servidor.
**JSON-RPC** es el formato de mensajes que usa MCP para solicitudes, respuestas y
notificaciones; los **metadatos** son información adicional adjunta a un mensaje.
Una **caché** almacena temporalmente resultados para reutilizarlos; un **inquilino** es una
organización u otro cliente aislado.

Sigue esta ruta: ejecuta el cliente local, lee los tres escenarios, comprueba que los entiendes
y luego decide si quieres explorar la
[guía de servidores de Microsoft](microsoft-mcp-servers.md). La guía es una
opción que puedes seguir antes de continuar al [Módulo 10: Crear flujos de trabajo de MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Objetivos de aprendizaje

Al terminar este módulo, podrás:

- Analizar los requisitos de integración de la atención al cliente, la atención sanitaria y las finanzas.
- Crear y probar una aplicación MCP con herramientas, recursos y prompts.
- Distinguir las capacidades del protocolo de las políticas del host, del proveedor y de autorización.
- Evaluar una implementación externa mediante fuentes y evidencia ejecutable.
- Diseñar experimentos de enrutamiento, gestión de prompts y generación sujeta a revisión.

## Ejecutar la aplicación de aprendizaje

Empieza con el [ejemplo de Python](samples/python/README.md). Usa el
SDK oficial `mcp==2.3.0` y solo datos sintéticos. No se necesitan cuentas, claves de API, descargas de modelos,
historiales de pacientes, bases de datos ni recursos de pago.

El [servidor](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) expone tres herramientas de solo lectura, un recurso
y un prompt. El [cliente](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) inicia ese servidor mediante
la entrada y salida estándar (stdio), descubre sus capacidades y llama a cada
función. Sigue el README del ejemplo para ejecutarlo una vez y deja abierta la salida JSON
mientras lees los escenarios de abajo. Si se agota el tiempo de espera del descubrimiento, consulta la
sección de solución de problemas del ejemplo y usa los valores esperados indicados para seguir
los conceptos mientras investigas el error.

Un lenguaje ejecutable permite comparar las lecciones del dominio. Para otros lenguajes,
estudia las implementaciones funcionales de los ejemplos versionados
[de C#](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
y [de Java](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Son artefactos independientes del Módulo 04, no implementaciones en C#/Java de
estos escenarios del Módulo 07.

### Cambios en el protocolo

El [registro de cambios del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
describe los cambios relevantes para estos ejemplos. El SDK se encarga de los mensajes del protocolo
para que el código de la aplicación pueda centrarse en sus herramientas y datos.

- Las solicitudes modernas son autónomas; no requieren un
  intercambio `initialize`/`notifications/initialized` ni una sesión a nivel de protocolo.
- `server/discover` anuncia las versiones y capacidades compatibles.
- Cada solicitud incluye la versión del protocolo y las capacidades del cliente en `_meta`.
  Los resultados incluyen `resultType` para identificar su tipo. En el caso de resultados almacenables en caché,
  `ttlMs` indica el tiempo de vigencia en milisegundos y `cacheScope` indica
  si la respuesta está destinada a ser pública o privada.
- Los recursos inexistentes usan `-32602` de JSON-RPC; las revisiones no compatibles usan `-32022`.
- Las solicitudes de Streamable HTTP requieren `Mcp-Method` y, cuando corresponda, `Mcp-Name`.
  Este ejemplo usa stdio y **no prueba encabezados HTTP ni la autorización remota**.
- Las aplicaciones nuevas no deberían adoptar Roots, Sampling ni Logging, que están obsoletos.
  Mantén las llamadas a proveedores de modelos en la aplicación y los diagnósticos de stdio en stderr.

El SDK se encarga de las envolturas. `Client(mode="2026-07-28")` de Python por sí solo no
demuestra el descubrimiento: ese modo inicializa un resultado de descubrimiento local. El ejemplo
envía explícitamente la solicitud de descubrimiento al subproceso y adopta la respuesta validada.
El SDK también puede admitir clientes antiguos; este no es un ejemplo de rechazo de versiones heredadas.

## Tres escenarios ilustrativos

Son **escenarios de formación inventados**, no informes sobre clientes identificados o anónimos.
No hay reducciones de costos, mejoras clínicas, mejoras en la velocidad de
implementación ni certificaciones de cumplimiento medidas que los respalden.

### Escenario 1: Atención al cliente empresarial

**Problema:** Distintos equipos de atención al cliente quieren ofrecer respuestas coherentes mientras experimentan
con distintos proveedores de modelos. El conocimiento compartido no debería depender de los datos de entrenamiento de un modelo
ni permitir que el modelo actualice cuentas de clientes.

**Diseño de la aplicación:** Pon los artículos de atención al cliente aprobados detrás de una herramienta de solo lectura,
haz visibles sus revisiones y expón un prompt de revisión reutilizable. El host
elige el modelo y presenta la respuesta propuesta a una persona revisora. Una herramienta aparte
para redactar tickets, si se añade más adelante, necesita su propia política de autorización y confirmación;
un prompt que solicite aprobación no es un mecanismo de cumplimiento.

**Pruébalo:** Busca `support` en la salida del cliente. El cliente llama a
`lookup_support_article` con `topic="billing"`.
El resultado contiene el artículo `KB-DEMO-001`, su revisión, instrucciones fijas y
`requires_human_review=true`. El tema `account_access` advierte que no se deben pedir
contraseñas ni tokens de acceso. Los temas desconocidos generan errores explícitos de herramienta.

El prompt `review_support_response` incluye el artículo seleccionado y su revisión.
Recuperar un prompt no ejecuta un modelo ni envía una respuesta a un cliente. El recurso
`training://scenarios` describe el conjunto de datos fijo y los límites de los datos.

**Lección:** MCP estandariza la interfaz para acceder al contexto aprobado. El enrutamiento de modelos,
el almacenamiento de credenciales, el aislamiento de cachés, la aplicación de revisiones y los permisos del sistema de tickets
siguen siendo responsabilidad de la aplicación. Las anotaciones de las herramientas son indicaciones,
no controles de acceso.

**Ejercicio de diseño:** Propón una clave de caché que incluya el inquilino, la revisión del artículo,
el contexto de autorización y la configuración del modelo. Explica cómo revocar el acceso
invalida las respuestas almacenadas en caché. No almacenes en caché el texto de los clientes solo porque dos
solicitudes parezcan similares.

**Mide antes de afirmar que hay una mejora:** Usa las mismas preguntas sintéticas y
los mismos criterios de revisión para cada proveedor. Registra por separado la corrección de las respuestas, la atribución de fuentes,
la latencia, los tokens y los datos de precios reales. El ejemplo no realiza llamadas a modelos,
así que no aporta evidencia sobre costos de modelos ni calidad de las respuestas.

### Escenario 2: Referencias sanitarias y revisión humana

**Problema:** Un equipo clínico quiere practicar la revisión de resúmenes generados por IA
sin exponer datos de pacientes ni confundir la recuperación de referencias con un diagnóstico.

**Diseño de la aplicación:** Empieza con un caso ficticio fijo y una procedencia explícita.
Una implementación real necesitaría verificación de identidad, autorización a nivel de registro,
acceso mínimo necesario, reglas de conservación y eventos de auditoría debidamente protegidos.
Una organización sanitaria debe evaluar de forma independiente los requisitos legales,
clínicos y contractuales aplicables; una configuración del SDK no puede certificar
el cumplimiento de HIPAA.

**Pruébalo:** Busca `healthcare` en la salida del cliente. El cliente llama a
`get_training_case` con `case_id="DEMO-001"` y devuelve un
flujo de trabajo ficticio y tres pasos de revisión: confirmar el conjunto de datos de prueba, comparar con
una fuente aprobada y solicitar la revisión de un profesional clínico cualificado para interpretar la información.
No acepta síntomas, antecedentes, identificadores de pacientes ni consultas arbitrarias.
Se rechazan otros identificadores de caso y los argumentos obligatorios que falten.

**Lección:** Define los límites de los datos antes de añadir un conector a un registro médico
electrónico (EHR). Este ejemplo recupera una referencia de formación; no
diagnostica, recomienda tratamientos, se integra con un EHR ni demuestra eficacia
clínica.

**Ejercicio de diseño:** Dibuja el límite de autorización entre el host, el servidor
MCP y el almacén de EHR. Decide dónde verificar el acceso del profesional que realiza la solicitud
en **cada solicitud**. Describe eventos de auditoría útiles sin incluir
texto de pacientes en los registros de diagnóstico.

**Mide antes de afirmar que hay una mejora:** Con conjuntos de datos de prueba sintéticos aprobados por médicos,
evalúa la fidelidad a las fuentes y la información omitida. El ejemplo no
demuestra seguridad clínica, eficacia en el mundo real ni cumplimiento legal: no se realizó
ningún estudio clínico, implementación real ni evaluación de cumplimiento.

### Escenario 3: Cálculos de riesgo financiero

**Problema:** Varios departamentos necesitan un cálculo reproducible con entradas explícitas
y una fórmula trazable, en lugar de cifras generadas por un modelo sin revisión.

**Diseño de la aplicación:** Mantén los cálculos deterministas en el código de la aplicación.
Expón entradas acotadas y resultados estructurados a través de MCP. Versiona la fórmula
independientemente del protocolo y conserva suficiente información de procedencia para su revisión.

**Pruébalo:** Busca `finance` en la salida del cliente. El cliente llama a
`estimate_demo_expected_loss` con estos argumentos de cadena:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

La fórmula de demostración multiplica la exposición por la probabilidad de incumplimiento
y luego por uno menos la tasa de recuperación. La pérdida esperada es de `"12.00"` USD.
El resultado incluye las cadenas de entrada, `formula_version="demo-el-v1"`,
`synthetic=true` y una limitación que aclara que no se trata de un modelo de riesgo
calibrado ni de asesoramiento financiero.

Los importes son cadenas decimales desde cero hasta `999999999.99`, con un máximo de dos
decimales. Las probabilidades y las tasas de recuperación van de cero a uno, con
un máximo de cuatro decimales. Se rechazan la notación científica, los valores no finitos y
las entradas fuera de rango. La aritmética `Decimal` evita las desviaciones del punto flotante
binario; el importe final se redondea a centavos con la regla de mitad hacia arriba.

**Lección:** Una fórmula reproducible no demuestra que el modelo esté calibrado,
que sea justo, que tenga aprobación regulatoria ni que sea adecuado para conceder préstamos o invertir.
Eso requiere evidencia y gobernanza independientes.

**Ejercicio de diseño:** Añade una segunda versión de la fórmula usando conjuntos de datos de prueba sintéticos.
Exige la selección explícita de la versión y casos de regresión en los límites de redondeo.
Explica cómo distinguiría un auditor un cambio en la fórmula de un cambio en las entradas.

**Mide antes de afirmar que hay una mejora:** Comprueba los resultados conocidos, los casos límite
y el comportamiento ante entradas rechazadas. Las pruebas verifican la aritmética y el comportamiento del transporte,
no la precisión predictiva del riesgo, la detección de fraude ni el cumplimiento normativo.

## Aprende de proyectos externos documentados

Lee la [guía de servidores MCP de Microsoft](microsoft-mcp-servers.md) para consultar las fuentes,
los límites de configuración y el estado de compatibilidad de cada servidor. Un repositorio público
o una página web accesible no demuestra la compatibilidad con el protocolo `2026-07-28`.

### Automatización del navegador con Playwright MCP

El [código fuente de Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
describe herramientas de navegador que usan instantáneas de accesibilidad estructuradas.
Una instantánea de accesibilidad representa los elementos accesibles de la página
y sus relaciones como datos estructurados.
Usa la implementación del editor en lugar de reconstruirla con una API
`createServer` inventada.

Para hacer un experimento de aprendizaje, usa un perfil de navegador aislado y una página local
desechable. Pide primero navegar e inspeccionar; luego compara cualquier prueba generada
con aserciones explícitas. Trata el contenido de las páginas como entrada no confiable.
El acceso al navegador puede exponer credenciales y realizar escrituras; MCP por sí solo no
crea un entorno aislado para el navegador ni hace que todas las interacciones sean auditables.

Antes de depender de Playwright MCP, comprueba las revisiones del protocolo compatibles y
el comportamiento del navegador para la versión que utilices; mide por separado
los efectos en la productividad.

### Azure MCP y el alojamiento son aspectos distintos

El [README de Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
describe herramientas para servicios de Azure y opciones independientes de alojamiento remoto.
Azure MCP Server no es sinónimo de alojamiento administrado para aplicaciones MCP arbitrarias.
Si decides implementar una aplicación, usa las plantillas de implementación documentadas;
en esta lección no hay ningún recurso personalizado `mcp.microsoft.com/v1` ejecutable.

Para hacer un experimento, identifica una operación de solo lectura y el rol con los privilegios mínimos
que requiere antes de conectar una cuenta. No habilites operaciones de escritura
solo para explorar el catálogo.

Comprueba el acceso a los servicios de Azure, la implementación, la configuración de identidad, los límites de permisos en la nube
y las revisiones del protocolo para tu propio entorno.

### NLWeb y Foundry

El [README de NLWeb](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
describe interfaces conversacionales para sitios web que usan contenido web estructurado y
una capacidad `ask` accesible mediante MCP. Presenta implementaciones de prueba de concepto,
no una garantía general para todas las implementaciones.

El [antiguo repositorio experimental de Foundry](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
ahora dirige a los usuarios a una versión preliminar del servidor MCP remoto de Foundry. No sigas las
antiguas instrucciones experimentales de lanzamiento como si correspondieran al servicio actual.

Comprueba la compatibilidad con el protocolo y la preparación para producción de una implementación concreta;
no des por sentado que ninguno de los proyectos ha medido resultados para clientes.

## Proyectos prácticos

Son ejercicios de ampliación, no ejemplos adicionales terminados o probados.
Empieza localmente con conjuntos de datos de prueba sintéticos y proveedores simulados.

### Proyecto 1: Crear enrutamiento entre varios proveedores

**Objetivo:** Mantener una interfaz MCP mientras se comparan tres adaptadores de modelos.

Implementa una política de enrutamiento del lado del host con identificadores explícitos de proveedor y modelo.
Empieza con tres stubs locales deterministas y luego prueba proveedores no disponibles,
tiempos de espera y formatos de respuesta diferentes. Mantén las credenciales de los proveedores fuera
de las instrucciones y del control de versiones. Añade una caché que tenga en cuenta al inquilino solo después de especificar sus
reglas de invalidación. Informa las decisiones de enrutamiento, la latencia y los errores sin
registrar los cuerpos de solicitudes sensibles.

**Evidencia de aceptación:** Ejecuta el mismo conjunto de fixtures a través de cada adaptador; muestra
qué proveedor gestionó cada solicitud, prueba la propagación de tiempos de espera y demuestra
que una entrada de caché no puede cruzar los límites de inquilino ni de autorización. Un panel
solo es útil si refleja estas mediciones, en lugar de ahorros inventados.

### Proyecto 2: Gestionar versiones de instrucciones aprobadas

**Objetivo:** Versionar, revisar y recuperar instrucciones mediante una API coherente.

Amplía el escenario de soporte con un almacén de instrucciones con versiones. Separa las versiones de borrador y
las aprobadas, aplica la aprobación en el código de la aplicación y autoriza las lecturas
y los cambios de forma independiente. Incluye la versión de la instrucción en los registros de evaluación.
Para MCP moderno, no hagas que el catálogo de herramientas dependa de solicitudes anteriores
de una conexión; aplica el control de acceso a los datos protegidos en tiempo de ejecución.

**Evidencia de aceptación:** Muestra que un cambio no autorizado falla, que una versión no aprobada
no se puede ofrecer como aprobada y que se puede reproducir una evaluación
con una versión especificada. Usa solo un almacén de pruebas local.

### Proyecto 3: Generar contenido con revisión

**Objetivo:** Crear un flujo de generación con revisión, comentarios y procedencia.

Usa la herramienta de soporte y la instrucción para preparar el contexto para un stub de modelo local.
Mantén el contenido recuperado separado de las instrucciones de confianza. Almacena la revisión de la fuente,
la configuración del modelo y la decisión del revisor junto con cada borrador.
Haz que la publicación sea una operación independiente y autorizada explícitamente; no añadas escrituras reales
de correo electrónico, tickets ni redes sociales para este ejercicio.

**Evidencia de aceptación:** Demuestra la generación de borradores, las rutas de revisión aprobada y rechazada,
y una entrada que contenga instrucciones engañosas insertadas.
Mide la concordancia factual con los artículos fijos, no solo la fluidez del resultado.

## Direcciones futuras e investigación

Considera estos puntos como preguntas por investigar, no como garantías implementadas del protocolo:

- ¿Cómo deberían interactuar la autorización y la vigencia de la caché entre organizaciones?
- ¿Qué flujos de trabajo multimodales se benefician de los recursos MCP en lugar de la entrada de herramientas?
- ¿Cómo puede un host comparar los cambios de esquema, permisos y versiones antes de habilitar
  un servidor actualizado?
- ¿Qué pruebas debería exigir un registro más allá de la descripción del publicador?
- ¿Cómo debería una implementación en el borde equilibrar los límites de recursos con la latencia de respuesta?

Compara las propuestas con la
[especificación actual](https://modelcontextprotocol.io/specification/2026-07-28/)
y las [extensiones](https://modelcontextprotocol.io/extensions/overview).
No describas una extensión de cumplimiento propuesta ni un proceso de certificación como
una función que ya existe.

## Comprueba tu comprensión

1. En el resultado del cliente, ¿qué campo muestra que el caso de atención médica es
   sintético? ¿Por qué ese resultado no demuestra eficacia clínica?
2. Verifica que `finance.expected_loss_usd` sea `"12.00"`. Calcula
   1,000 × 0.02 × (1 − 0.40) y compáralo con el resultado.
3. Si una instrucción solicita aprobación humana, ¿qué más debe hacer la aplicación
   antes de publicar una respuesta?

**Comprobación:** El campo `synthetic` del objeto de atención médica es `true`; un fixture
ficticio no es un estudio clínico. El cálculo es de 12 USD. La aplicación
debe aplicar la revisión y la autorización por sí misma: el texto de la instrucción no
impide una escritura.

## Ejercicios adicionales

1. Sustituye la política de aplicación de un escenario y conserva su interfaz MCP.
   Identifica qué pruebas deberían cambiar y cuáles deberían permanecer sin cambios.
2. Escribe una especificación técnica para un proyecto práctico, incluidos los límites
   de datos, el comportamiento ante fallos y los criterios de aceptación ejecutables.
3. Elige un servidor externo de la guía complementaria. Registra su versión exacta,
   la versión del host, el transporte, la respuesta de descubrimiento y el resultado de una herramienta de solo lectura.
   Registra cualquier paso que no puedas ejecutar y explica por qué.
4. Propón un experimento en otra industria. Separa los objetivos ilustrativos de
   los resultados medidos y especifica qué refutaría tu hipótesis.

## Recursos adicionales

- [SDK oficial de Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Ciclo de vida de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Autorización de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Directorio de proyectos MCP de Microsoft](https://github.com/microsoft/mcp)

## Resumen y próximos pasos

El ejemplo usa MCP para exponer referencias sintéticas y operaciones aritméticas
deterministas. La aplicación sigue siendo responsable de los permisos, la revisión y cualquier llamada
a modelos. Las descripciones de origen de los servidores externos no demuestran compatibilidad
ni seguridad.

Opcionalmente, explora la [guía de servidores de Microsoft](microsoft-mcp-servers.md), o
continúa el recorrido guiado con el [Módulo 10: Crear flujos de trabajo MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->