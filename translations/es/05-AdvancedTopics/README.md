# Temas avanzados de MCP

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Los ejemplos de Python usan **3.13.17** y el SDK oficial `mcp` **2.3.0**.
El ejemplo de OAuth usa Java **25.0.5.1+2**, Spring AI **2.1.0** y MCP Java
SDK **2.2.0**. Consulta los [ejemplos ejecutables](./samples/README.md) para ver todas las versiones fijadas de los proveedores
y la [configuración de OAuth](./mcp-oauth2-demo/README.md) para las versiones de Maven y Spring Boot.

[![MCP avanzado: agentes de IA seguros, escalables y multimodales](../../../translated_images/es/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Selecciona la imagen para ver el video de la lección.

Explora la integración multimodal, la escalabilidad, la seguridad y la integración
empresarial en aplicaciones del Protocolo de Contexto de Modelo (MCP).

## Dónde encaja este módulo

La numeración de los módulos no indica el orden en que se debe leer cada lección. Vuelve a este
índice en dos momentos del recorrido guiado:

1. **Etapa 3: autorización.** Completa [seguridad del Módulo 02](../02-Security/README.md)
   y [autenticación simple](../03-GettingStarted/11-simple-auth/README.md).
   Después, sigue las lecciones de [OAuth](./mcp-oauth2-demo/README.md) y
   [Microsoft Entra ID](./mcp-security-entra/README.md), en ese orden. Vuelve
   a [pruebas](../03-GettingStarted/08-testing/README.md) y a la implementación.
2. **Etapa 5: temas avanzados.** Después del [Módulo 09](../09-CaseStudy/README.md),
   vuelve aquí y elige las otras lecciones según tus objetivos. Empieza con
   [integración](./mcp-integration/README.md) o elige un tema de la tabla.

Las lecciones de OAuth y Entra son de nivel intermedio; las demás son avanzadas.
Calcula **entre 60 y 120 minutos por lección**, sin contar la configuración, las descargas
ni el aprovisionamiento en la nube. El índice sirve para navegar, no es una lección cronometrada.

## Descripción general

Usa los ejemplos locales para aprender el comportamiento del protocolo y, antes de implementar,
evalúa por separado la identidad, la disponibilidad del servicio y la capacidad.

Las lecciones ejecutables usan el descubrimiento moderno y metadatos por solicitud, sin
un intercambio de inicialización ni una sesión de protocolo. Los ejemplos obsoletos de Roots y Sampling
se han sustituido por un contexto explícito y llamadas directas al proveedor.
Tasks es una extensión opcional, no una función experimental del núcleo.
Una solicitud de varios intercambios de ida y vuelta (MRTR) permite que un servidor solicite información adicional y
que el cliente reintente la operación con la respuesta.

## Objetivos de aprendizaje

Al final de esta lección, podrás:

- Implementar capacidades multimodales en frameworks MCP
- Diseñar arquitecturas MCP escalables para escenarios de alta demanda
- Aplicar las prácticas recomendadas de seguridad de acuerdo con los principios de seguridad de MCP
- Integrar MCP con sistemas y frameworks de IA empresariales
- Optimizar el rendimiento y la confiabilidad en entornos de producción

## Lecciones y proyectos de ejemplo

| Enlace | Título | Descripción |
| ------ | ------- | ------------- |
| [5.1 Integración con Azure](./mcp-integration/README.md) | Integración con Azure | Aprende a integrar tu servidor MCP en Azure |
| [5.2 Ejemplo multimodal](./mcp-multi-modality/README.md) | Ejemplos multimodales de MCP | Ejemplos de audio, imágenes y respuestas multimodales |
| [5.3 Ejemplo de OAuth2 para MCP](./mcp-oauth2-demo/README.md) | Demostración de OAuth2 | Autorización local vinculada a recursos y herramientas MCP reales; la implementación en Azure requiere configuración y validación por separado. |
| [5.4 Contexto explícito](./mcp-root-contexts/README.md) | Contexto explícito | Pasa el contexto mediante argumentos, URI de recursos y referencias gestionadas por el servidor y autorizadas |
| [5.5 Enrutamiento](./mcp-routing/README.md) | Enrutamiento | Aprende distintos tipos de enrutamiento |
| [5.6 Llamar a un modelo directamente](./mcp-sampling/README.md) | Llamar a un modelo directamente | Sustituye Sampling, ya obsoleto, por llamadas a proveedores acotadas y configuradas explícitamente |
| [5.7 Escalado](./mcp-scaling/README.md) | Escalado | Aprende sobre el escalado |
| [5.8 Seguridad](./mcp-security/README.md) | Seguridad | Protege tu servidor MCP |
| [5.9 Ejemplo de búsqueda web](./web-search-mcp/README.md) | MCP de búsqueda web | Servidor y cliente MCP de Python integrados con SerpAPI para búsquedas web, de noticias y de productos en tiempo real, además de preguntas y respuestas. Muestra la orquestación de varias herramientas, la integración de API externas y un manejo robusto de errores. |
| [5.10 Transmisión en tiempo real](./mcp-realtimestreaming/README.md) | Transmisión | La transmisión de datos en tiempo real se ha vuelto esencial en el mundo actual, impulsado por los datos, donde las empresas y aplicaciones necesitan acceso inmediato a la información para tomar decisiones oportunas. |
| [5.11 Búsqueda web en tiempo real](./mcp-realtimesearch/README.md) | Búsqueda web | Cómo la búsqueda web en tiempo real transforma MCP al ofrecer un enfoque estandarizado para gestionar el contexto entre modelos de IA, motores de búsqueda y aplicaciones. |
| [5.12 Autenticación de Entra ID para servidores del Protocolo de Contexto de Modelo](./mcp-security-entra/README.md) | Autenticación de Entra ID | Microsoft Entra ID ofrece una solución robusta de administración de identidades y acceso basada en la nube, que ayuda a garantizar que solo los usuarios y aplicaciones autorizados puedan interactuar con tu servidor MCP. |
| [5.13 Integración de agentes de Microsoft Foundry](./mcp-foundry-agent-integration/README.md) | Integración de Microsoft Foundry | Aprende a integrar servidores del Protocolo de Contexto de Modelo con agentes de Microsoft Foundry para habilitar una potente orquestación de herramientas y capacidades de IA empresarial con conexiones estandarizadas a fuentes de datos externas. |
| [5.14 Ingeniería de contexto](./mcp-contextengineering/README.md) | Ingeniería de contexto | Las oportunidades futuras de las técnicas de ingeniería de contexto para servidores MCP, incluida la optimización del contexto, su gestión dinámica y las estrategias para una ingeniería de prompts eficaz en frameworks MCP. |
| [5.15 Transporte personalizado de MCP](./mcp-transport/README.md) | Transporte personalizado | Aprende a implementar mecanismos de transporte personalizados para escenarios especializados de comunicación de MCP. |
| [5.16 Análisis detallado de las funciones del protocolo](./mcp-protocol-features/README.md) | Funciones del protocolo | Domina funciones avanzadas del protocolo, como las notificaciones de progreso, la cancelación de solicitudes, las plantillas de recursos y los patrones de manejo de errores. |
| [5.17 Razonamiento multiagente adversarial](./mcp-adversarial-agents/README.md) | Agentes adversariales | Usa dos agentes con posturas opuestas que comparten un único conjunto de herramientas MCP para detectar alucinaciones, sacar a la luz casos límite y obtener resultados mejor calibrados mediante un debate estructurado. |
| [5.18 Agente alojado con Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Opcional: requiere la nube.** Crea un agente alojado en Python o .NET que obtenga sus herramientas de una caja de herramientas de Microsoft Foundry; pregunta al usuario antes de usar herramientas que requieran aprobación, fija las versiones de la caja de herramientas y usa la búsqueda de herramientas. Requiere Azure (recursos de pago). |
| [5.19 Extensiones beta](./mcp-beta-extensions/README.md) | Extensiones | **Optativa.** Compara Skills, Server Cards y Events según la etapa del ciclo de vida y la fecha; después, ejecuta un fixture local de Events en modo de sondeo. Ninguna de estas funciones es obligatoria en el núcleo. |
| [5.20 Extensión Tasks: devuelve una tarea, no una promesa](./mcp-tasks/README.md) | Extensiones | Negocia la extensión beta Tasks, devuelve un identificador persistente de tarea para una llamada prolongada a una herramienta y, luego, consulta su estado, proporciona información con `tasks/update`, cancélala y reanúdala tras reiniciar. Tasks permanece sin usar si no se habilita explícitamente. |
| [5.21 Política de gateway: autoriza la solicitud que realmente reenvía un gateway](./mcp-gateway-policy/README.md) | Gateways | Comprueba el enrutamiento y los encabezados `Mcp-Param-*` en relación con el cuerpo, autoriza a partir del token, eleva los ámbitos de permisos, propaga el contexto de rastreo W3C y reintenta de forma segura las escrituras fallidas. Python y TypeScript, con una política de APIM opcional. |
| [5.22 Autenticación empresarial: ¿quién emitió este token y para quién?](./mcp-enterprise-auth/README.md) | Autorización empresarial (optativa) | Compara la delegación de usuarios, las credenciales de cliente y el intercambio Enterprise-Managed Authorization ID-JAG según el emisor y la audiencia, usando solo emisores locales. Python y TypeScript. |
## Ejecutar y validar

Para los ejemplos locales de Python, abre PowerShell en `05-AdvancedTopics` y
crea y activa un entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

El cliente imprime el protocolo seleccionado, las herramientas, un recurso y un
resultado de observación acotado. El comando de prueba informa un resumen de aprobado/reprobado. Si una
directiva de PowerShell impide la activación, usa `.\.venv\Scripts\python.exe`
en lugar de `python` en cada comando. Si no se puede instalar una dependencia,
comprueba tu versión de Python y el error del paquete antes de volver a ejecutarlo.

En Windows con Python 3.13.14, el cliente stdio y el cuaderno sin conexión agotaron el tiempo
de espera durante el descubrimiento sin `PYTHONUNBUFFERED=1`; establecerlo como se muestra permitió
que ambos se ejecutaran. Se desconoce la causa subyacente, y la solución alternativa puede comportarse
de manera diferente con Python 3.13.17. Si el descubrimiento sigue agotando el tiempo de espera, usa el
ejercicio de cola en proceso e informa del fallo en lugar de considerarlo una
ejecución correcta.

El [índice de ejemplos](./samples/README.md) relaciona cada lección con el código fuente ejecutable.
Las pruebas usan clientes MCP oficiales reales con límites de proveedores/nube simulados.
El [cuaderno sin conexión](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
no requiere credenciales de nube. Para la integración con agentes, usa el puente de Python
y el ejercicio de protocolo sin conexión.

**NO VERIFICADO:** Azure/Foundry en vivo, proveedores de identidad externos, SerpAPI
y la implementación del intermediario no se han probado aquí porque los recursos y las credenciales
necesarios no estaban disponibles. No se han medido las características de carga;
mídalas en tu implementación.
Los datos locales sintéticos están etiquetados explícitamente y nunca
se usan como alternativa de producción. Los ejemplos HTTP de aritmética local no son implementaciones seguras;
usa el ejemplo de OAuth para un transporte protegido y revisa los requisitos actuales de
[autorización](./mcp-security/README.md).

## Referencias adicionales

Para obtener la información más actualizada sobre temas avanzados de MCP, consulta:

- [Documentación de MCP](https://modelcontextprotocol.io/)
- [Especificación de MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Repositorio de GitHub](https://github.com/modelcontextprotocol)
- [Proyecto Abierto de Seguridad de Aplicaciones a Nivel Mundial (OWASP)][owasp] -
  Riesgos de seguridad y mitigaciones
- [Taller de seguridad de Sherpa](https://azure-samples.github.io/sherpa/) -
  Formación práctica en seguridad

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Conclusiones clave

- Las implementaciones de MCP multimodales amplían las capacidades de la IA más allá del procesamiento de texto
- Escala las implementaciones empresariales con escalado horizontal y vertical medido
- Las medidas de seguridad integrales protegen los datos y garantizan un control de acceso adecuado
- Integra Azure OpenAI y Microsoft Foundry mediante límites explícitos
- Optimiza la arquitectura y gestiona los recursos deliberadamente

## Ejercicio

Diseña una implementación de MCP de nivel empresarial para un caso de uso específico:

1. Identifica los requisitos multimodales de tu caso de uso
2. Describe los controles de seguridad necesarios para proteger los datos confidenciales
3. Diseña una arquitectura escalable que pueda gestionar cargas variables
4. Planifica los puntos de integración con los sistemas de IA empresariales
5. Documenta los posibles cuellos de botella de rendimiento y las estrategias de mitigación

## Recursos adicionales

- [Documentación de Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Documentación de Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)

---

## Qué sigue

En la etapa 3, empieza con [OAuth](./mcp-oauth2-demo/README.md). En la etapa 5,
empieza con [integración](./mcp-integration/README.md) o usa la tabla de lecciones
para elegir un tema avanzado. Después de terminar los temas que hayas elegido, continúa con las
[contribuciones de la comunidad](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->