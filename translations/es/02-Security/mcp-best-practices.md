# Referencia rápida de seguridad de MCP

Esta lección se basa en la [especificación MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivel:** Referencia de nivel intermedio. **Tiempo estimado:** 30 minutos, sin incluir
la configuración.

**Requisitos previos:** Complete primero la [lección de seguridad](./README.md) . La
audiencia de un token **audience** identifica el servicio al que está destinado; su **scope**
indica una operación permitida. Consulte los [términos avanzados](./README.md#terms-for-the-advanced-references)
para conocer la terminología de OAuth y de las solicitudes.

## Objetivos de aprendizaje

Después de leer esta referencia, podrá:

- Identificar las comprobaciones de autenticación, autorización y gestión de entradas para una herramienta.
- Explicar por qué un identificador de estado o un filtro de contenido no concede permisos.

## Cómo usar esta referencia

En una primera revisión, céntrese en los controles obligatorios, la validación de entradas,
la autenticación y el estado de la aplicación. Las secciones restantes ofrecen
ideas opcionales para implementaciones más complejas, no una lista de productos que deba instalar.
Por ejemplo, si una herramienta lee un archivo, compruebe que el solicitante pueda leerlo
y que la ruta resuelta permanezca dentro del directorio permitido.

**Comprobación:** ¿Basta con un identificador de archivo impredecible para autorizar la lectura?
No. Verifique al solicitante y su acceso a ese archivo específico en cada solicitud.
Utilice la [referencia de controles](./mcp-security-controls.md) para una revisión más profunda.

Esta guía integral describe las prácticas recomendadas esenciales de seguridad para
implementar sistemas basados en Model Context Protocol (MCP) según la
**especificación MCP 2026-07-28** y los estándares actuales del sector. Estas
prácticas abordan tanto los problemas tradicionales de seguridad como las amenazas específicas de la IA
propias de las implementaciones de MCP.

Utilice la [especificación de `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/),
[los requisitos de autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
y [la guía oficial de seguridad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
como fuentes de los requisitos del protocolo.

## Modelo de solicitud actual

Envíe la versión reservada del protocolo, la identidad del cliente y sus capacidades en
`_meta` en cada solicitud. HTTP también requiere `MCP-Protocol-Version`,
`Mcp-Method`, y `Mcp-Name` para las operaciones con nombre. Utilice `server/discover`;
no hay intercambio inicial ni sesión de protocolo. Valide Host y Origin antes de
procesar la solicitud. Utilice `resultType` e indicaciones de caché privada para los datos que dependen del solicitante.

Utilice MRTR para entradas adicionales, vuelva a autorizar cada reintento y vincule el
`requestState` protegido con su principal, operación y vencimiento. Trate la salida de las herramientas y
el texto de los recursos como datos no confiables. Utilice argumentos explícitos e
identificadores vinculados al principal, no una conexión, para el estado de la aplicación. Consulte la
[lista de comprobación completa del modelo de solicitud](./README.md#secure-the-current-request-model)
y el [ejemplo de autorización](./samples/cimd-dcr-auth/README.md).

## Requisitos críticos de seguridad

### Controles de seguridad obligatorios (Requisitos obligatorios)

1. **Validación de tokens**: Los servidores MCP **NO DEBEN** aceptar tokens que no se hayan emitido explícitamente para el propio servidor MCP
2. **Verificación de la autorización**: Los servidores MCP que implementan autorización **DEBEN** verificar TODAS las solicitudes entrantes
3. **Consentimiento del usuario**: Los servidores proxy MCP que utilizan ID de cliente estáticos de terceros **DEBEN** obtener el consentimiento explícito para cada cliente MCP antes de reenviar un flujo de autorización
4. **Seguridad de los identificadores de estado**: Los servidores MCP **NO DEBEN** considerar la posesión de un
	identificador de estado de la aplicación como autenticación y **DEBEN** autorizar cada
	solicitud que utilice uno

## Prácticas fundamentales de seguridad

### 1. Validación y saneamiento de entradas
- **Validación de entradas**: Valide los argumentos de las herramientas con respecto a los esquemas y las reglas de negocio. Trate el contenido recuperado como no confiable; la validación por sí sola no puede impedir todas las inyecciones de prompts.
- **Aplicación de esquemas de parámetros**: Implemente una validación estricta de esquemas JSON para todos los parámetros de herramientas y las entradas de API
- **Filtrado de contenido**: Utilice herramientas de detección como Microsoft Prompt Shields y Azure Content Safety cuando corresponda; un resultado favorable no garantiza que el contenido sea seguro
- **Saneamiento de salidas**: Valide y sanee todas las salidas del modelo antes de presentarlas a los usuarios o a los sistemas posteriores

### 2. Excelencia en autenticación y autorización  
- **Proveedores de identidad externos**: Delegue la autenticación en proveedores de identidad consolidados (Microsoft Entra ID, proveedores de OAuth 2.1) en lugar de implementar una autenticación personalizada
- **Registro de clientes**: Prefiera Client ID Metadata Documents o el registro previo; utilice Dynamic Client Registration, que está obsoleto, solo por compatibilidad
- **Descubrimiento de OAuth**: Publique los metadatos de recursos de RFC 9728 y un
  `resource_metadata` de desafío. Incluya el `resource` de RFC 8707 tanto en las
  solicitudes de autorización como en las de token
- **PKCE y validación de respuestas**: Utilice S256. Si está presente un `iss`
  de RFC 9207, valídelo mediante una comparación exacta antes del intercambio de tokens, incluso si no se anunció su compatibilidad;
  rechace la ausencia de `iss` cuando se haya anunciado su compatibilidad
- **Credenciales vinculadas al emisor**: Vincule los registros y los tokens al emisor;
  vuelva a registrarlos al cambiar de servidor de autorización
- **Obtención de metadatos**: Aplique controles de identidad CIMD/validación de redirecciones y SSRF
  para las direcciones resueltas, las redirecciones, los cambios de DNS, los tamaños y los tiempos de espera
- **Permisos granulares**: Implemente permisos granulares específicos de cada herramienta, siguiendo el principio de mínimo privilegio
- **Gestión del ciclo de vida de los tokens**: Utilice tokens de acceso de corta duración con rotación segura y una validación adecuada de la audiencia
- **Autenticación multifactor**: Exija MFA para el acceso administrativo de personas; utilice credenciales no interactivas adecuadas para las cargas de trabajo de servicios

### 3. Protocolos de comunicación segura
- **Seguridad de la capa de transporte**: Utilice HTTPS con una validación adecuada de certificados
	para las comunicaciones MCP remotas por HTTP; utilice aislamiento de procesos y
	credenciales de entorno para los servidores stdio locales
- **Cifrado de extremo a extremo**: Implemente capas adicionales de cifrado para los datos altamente sensibles en tránsito y en reposo
- **Gestión de certificados**: Mantenga una gestión adecuada del ciclo de vida de los certificados mediante procesos de renovación automatizados
- **Aplicación de la versión del protocolo**: Utilice MCP `2026-07-28`, incluya los metadatos de versión
	requeridos en cada solicitud y rechace las versiones no compatibles

### 4. Limitación avanzada de tasas y protección de recursos
- **Limitación de tasas multicapa**: Implemente la limitación de tasas por usuario, credencial,
  operación, herramienta y recurso para evitar abusos
- **Limitación de tasas adaptable**: Utilice una limitación de tasas basada en aprendizaje automático que se adapte a los patrones de uso y a los indicadores de amenazas
- **Gestión de cuotas de recursos**: Establezca límites adecuados para los recursos computacionales, el uso de memoria y el tiempo de ejecución
- **Protección contra DDoS**: Implemente sistemas integrales de protección contra DDoS y análisis de tráfico

### 5. Registro y supervisión integrales
- **Registro estructurado de auditoría**: Implemente registros detallados y consultables para todas las operaciones de MCP, las ejecuciones de herramientas y los eventos de seguridad
- **Supervisión de seguridad en tiempo real**: Implemente sistemas SIEM con detección de anomalías mediante IA para las cargas de trabajo de MCP
- **Registro conforme a la privacidad**: Registre los eventos de seguridad respetando los requisitos y las normativas de privacidad de datos
- **Integración con la respuesta a incidentes**: Conecte los sistemas de registro a flujos de trabajo automatizados de respuesta a incidentes

### 6. Prácticas reforzadas de almacenamiento seguro
- **Módulos de seguridad de hardware**: Utilice almacenamiento de claves respaldado por HSM (Azure Key Vault, AWS CloudHSM) para operaciones criptográficas críticas
- **Gestión de claves de cifrado**: Implemente una rotación, segregación y controles de acceso adecuados para las claves de cifrado
- **Gestión de secretos**: Almacene todas las claves de API, los tokens y las credenciales en sistemas dedicados de gestión de secretos
- **Clasificación de datos**: Clasifique los datos según sus niveles de sensibilidad y aplique las medidas de protección adecuadas

### 7. Gestión avanzada de tokens
- **Prevención del reenvío de tokens**: Prohíba explícitamente los patrones de reenvío de tokens que eluden los controles de seguridad
- **Validación de audiencia**: Verifique siempre que las declaraciones de audiencia de los tokens coincidan con la identidad del servidor MCP de destino
- **Autorización basada en declaraciones**: Implemente una autorización granular basada en las declaraciones de los tokens y los atributos de los usuarios
- **Vinculación de tokens**: Valide que los tokens estén destinados al recurso MCP previsto y
	vincule los identificadores de estado de la aplicación en el servidor al principal autenticado

### 8. Estado seguro de la aplicación

- **Identificadores de estado criptográficos**: Genere identificadores opacos y no deterministas
	para el estado que se mantiene entre solicitudes
- **Vinculación específica del usuario**: Vincule cada identificador en el servidor al
	principal autenticado; no confíe en un ID de usuario proporcionado por el cliente
- **Controles del ciclo de vida**: Establezca el vencimiento y la revocación de los identificadores, y defina cómo los solicitantes
	se recuperan de un estado obsoleto
- **Autorización por solicitud**: Vuelve a comprobar la autorización cada vez que se
	presenta un identificador; un identificador es un nombre, no una credencial

### 9. Controles de seguridad específicos para IA
- **Defensa contra la inyección de prompts**: Implementa Microsoft Prompt Shields con técnicas de resaltado, delimitadores y marcado de datos
- **Prevención del envenenamiento de herramientas**: Valida los metadatos de las herramientas, supervisa los cambios dinámicos y verifica su integridad
- **Validación de la salida del modelo**: Analiza las salidas del modelo para detectar posibles filtraciones de datos, contenido dañino o infracciones de las políticas de seguridad
- **Protección de la ventana de contexto**: Implementa controles para prevenir el envenenamiento de la ventana de contexto y los ataques de manipulación

### 10. Seguridad de la ejecución de herramientas
- **Aislamiento de la ejecución**: Ejecuta las herramientas en entornos aislados y en contenedores, con límites de recursos
- **Aislamiento del sistema de archivos**: Canonicaliza las rutas y resuelve los enlaces simbólicos antes de hacer cumplir
  el directorio permitido; un parámetro de ruta o un URI de recurso no constituye autorización
- **Separación de privilegios**: Ejecuta las herramientas con los privilegios mínimos necesarios y con cuentas de servicio separadas
- **Aislamiento de red**: Implementa la segmentación de red para los entornos de ejecución de herramientas
- **Supervisión de la ejecución**: Supervisa la ejecución de herramientas para detectar comportamientos anómalos, uso de recursos e infracciones de seguridad

### 11. Validación continua de la seguridad
- **Pruebas de seguridad automatizadas**: Integra pruebas de seguridad en los procesos de CI/CD con herramientas como GitHub Advanced Security
- **Gestión de vulnerabilidades**: Analiza periódicamente todas las dependencias, incluidos los modelos de IA y los servicios externos
- **Pruebas de penetración**: Realiza evaluaciones de seguridad periódicas dirigidas específicamente a las implementaciones de MCP
- **Revisiones de código de seguridad**: Implementa revisiones de seguridad obligatorias para todos los cambios de código relacionados con MCP

### 12. Seguridad de la cadena de suministro para la IA
- **Verificación de componentes**: Verifica la procedencia, la integridad y la seguridad de todos los componentes de IA (modelos, incrustaciones, API)
- **Gestión de dependencias**: Mantén inventarios actualizados de todas las dependencias de software e IA con seguimiento de vulnerabilidades
- **Repositorios de confianza**: Utiliza fuentes verificadas y de confianza para todos los modelos, bibliotecas y herramientas de IA
- **Supervisión de la cadena de suministro**: Supervisa continuamente para detectar vulneraciones en proveedores de servicios de IA y repositorios de modelos

## Patrones de seguridad avanzados

### Notas heredadas

[Roots, Sampling, Logging y DCR están obsoletos, pero no se han eliminado](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Prefiere argumentos explícitos, API directas de proveedores de LLM, stderr/OpenTelemetry,
y CIMD o el registro previo. El registro de protocolo que se conserva usa
`_meta["io.modelcontextprotocol/logLevel"]`, no `logging/setLevel`.

### Arquitectura de confianza cero para MCP
- **Nunca confíes, verifica siempre**: Implementa la verificación continua de todos los participantes de MCP
- **Microsegmentación**: Aísla los componentes de MCP con controles granulares de red e identidad
- **Acceso condicional**: Implementa controles de acceso basados en riesgos que se adapten al contexto y al comportamiento
- **Evaluación continua de riesgos**: Evalúa dinámicamente la postura de seguridad según los indicadores de amenazas actuales

### Implementación de IA que protege la privacidad
- **Minimización de datos**: Expón únicamente los datos mínimos necesarios para cada operación de MCP
- **Privacidad diferencial**: Implementa técnicas que protejan la privacidad para el procesamiento de datos sensibles
- **Cifrado homomórfico**: Utiliza técnicas de cifrado avanzadas para realizar cálculos seguros sobre datos cifrados
- **Aprendizaje federado**: Implementa enfoques de aprendizaje distribuido que preserven la localidad y la privacidad de los datos

### Respuesta a incidentes para sistemas de IA
- **Procedimientos de incidentes específicos para IA**: Desarrolla procedimientos de respuesta a incidentes adaptados a las amenazas específicas de la IA y de MCP
- **Respuesta automatizada**: Implementa la contención y la corrección automatizadas de incidentes comunes de seguridad de IA  
- **Capacidades forenses**: Mantén la preparación forense ante vulneraciones de sistemas de IA y filtraciones de datos
- **Procedimientos de recuperación**: Establece procedimientos para recuperarse del envenenamiento de modelos de IA, los ataques de inyección de prompts y las vulneraciones de servicios

## Recursos y estándares de implementación

### 🏔️ Formación práctica en seguridad
- **[Taller de MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - Taller práctico integral para proteger servidores MCP en Azure
- **[Guía de seguridad de OWASP MCP para Azure](https://microsoft.github.io/mcp-azure-security-guide/)** - Arquitectura de referencia y guía de implementación de OWASP MCP Top 10

### Documentación oficial de MCP
- [Especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Especificación actual del protocolo MCP
- [Prácticas recomendadas de seguridad de MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Directrices oficiales de seguridad
- [Especificación de autorización de MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - Patrones de autorización HTTP
- [Transportes de MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Requisitos de transporte

### Soluciones de seguridad de Microsoft
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Protección avanzada contra la inyección de prompts
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Filtrado integral de contenido de IA
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Gestión empresarial de identidades y acceso
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Gestión segura de secretos y credenciales
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Análisis de seguridad del código y de la cadena de suministro

### Estándares y marcos de seguridad
- [Prácticas recomendadas de seguridad de OAuth 2.1](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Directrices actuales de seguridad de OAuth
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Riesgos de seguridad de las aplicaciones web
- [OWASP Top 10 para LLM](https://genai.owasp.org/download/43299/?tmstv=1731900559) - Riesgos de seguridad específicos de la IA
- [Marco de gestión de riesgos de IA del NIST](https://www.nist.gov/itl/ai-risk-management-framework) - Gestión integral de riesgos de IA
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Sistemas de gestión de seguridad de la información

### Guías y tutoriales de implementación
- [Azure API Management como puerta de enlace de autenticación de MCP](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Patrones de autenticación empresarial
- [Microsoft Entra ID con servidores MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integración con proveedores de identidad
- [Implementación del almacenamiento seguro de tokens](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Prácticas recomendadas para la gestión de tokens
- [IA confidencial](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Protege los datos y los modelos durante su uso mediante computación confidencial

### Recursos de seguridad avanzados
- [Ciclo de vida de desarrollo de seguridad de Microsoft](https://www.microsoft.com/sdl) - Prácticas de desarrollo seguro
- [Directrices de equipos rojos de IA](https://learn.microsoft.com/security/ai-red-team/) - Pruebas de seguridad específicas para IA
- [Modelado de amenazas para sistemas de IA](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Metodología de modelado de amenazas de IA
- [Ingeniería de privacidad para IA](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Técnicas de IA que protegen la privacidad

### Cumplimiento y gobernanza
- [Cumplimiento del RGPD para IA](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Cumplimiento de privacidad en sistemas de IA
- [Marco de gobernanza de IA](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Implementación de IA responsable
- [SOC 2 para servicios de IA](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Controles de seguridad para proveedores de servicios de IA
- [Cumplimiento de HIPAA para IA](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Requisitos de cumplimiento para IA en el sector sanitario

### DevSecOps y automatización
- [Proceso de DevSecOps para IA](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Procesos de desarrollo seguro de IA
- [Pruebas de seguridad automatizadas](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Validación continua de la seguridad
- [Seguridad de la infraestructura como código](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Despliegue seguro de infraestructura
- [Seguridad de contenedores para IA](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Seguridad de la contenerización de cargas de trabajo de IA

### Supervisión y respuesta a incidentes  
- [Azure Monitor para cargas de trabajo de IA](https://learn.microsoft.com/azure/azure-monitor/overview) - Soluciones integrales de supervisión
- [Respuesta a incidentes de seguridad de IA](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Procedimientos para incidentes específicos de IA
- [SIEM para sistemas de IA](https://learn.microsoft.com/azure/sentinel/overview) - Gestión de eventos e información de seguridad
- [Inteligencia sobre amenazas de Microsoft Sentinel](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integra fuentes de inteligencia sobre amenazas en la supervisión de seguridad

## 🔄 Mejora continua

### Mantente al día con la evolución de los estándares
- **Actualizaciones de la especificación de MCP**: Supervisa los cambios en la especificación oficial de MCP y los avisos de seguridad
- **Inteligencia sobre amenazas**: Suscríbete a fuentes de amenazas de seguridad de IA y bases de datos de vulnerabilidades  
- **Participación en la comunidad**: Participa en debates de la comunidad de seguridad de MCP y en grupos de trabajo
- **Evaluación periódica**: Realiza evaluaciones trimestrales de la postura de seguridad y actualiza las prácticas en consecuencia

### Contribuir a la seguridad de MCP
- **Investigación de seguridad**: Contribuye a la investigación de seguridad de MCP y a los programas de divulgación de vulnerabilidades
- **Intercambio de mejores prácticas**: Comparte implementaciones de seguridad y lecciones aprendidas con la comunidad
- **Desarrollo de estándares**: Participa en el desarrollo de especificaciones de MCP y en la creación de estándares de seguridad
- **Desarrollo de herramientas**: Desarrolla y comparte herramientas y bibliotecas de seguridad para el ecosistema de MCP

---

*Este documento refleja las mejores prácticas de seguridad de MCP al 9 de septiembre de 2026,
basadas en la especificación de MCP `2026-07-28`. Las prácticas de seguridad deben revisarse
periódicamente a medida que evolucionan el protocolo y el panorama de amenazas.*

## Conclusión

Autoriza cada operación de forma independiente, trata el contenido externo como no confiable
y protege el estado sin depender de la posesión de un identificador.

## Qué sigue

- Anterior: [Lección de seguridad](./README.md)
- Siguiente opcional: [Mejores prácticas de seguridad de MCP](./mcp-security-best-practices.md)
- Volver a: [Descripción general del módulo de seguridad](./README.md)
- Continúa el recorrido principal: [Autenticación simple](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->