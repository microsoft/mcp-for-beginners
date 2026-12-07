# Buenas prácticas de seguridad de MCP

Esta lección se dirige a [Especificación MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivel:** Referencia de intermedio a avanzado. **Tiempo estimado:** 30 minutos,
excluyendo la configuración.

**Requisitos previos:** Complete la [lección de seguridad](./README.md) primero. Un
**JWT** es un formato de token que contiene declaraciones; su audiencia identifica el
servicio previsto y su alcance indica las operaciones permitidas. El
[términos avanzados](./README.md#terms-for-the-advanced-references) explican MRTR,
PKCE y el registro de clientes.

## Objetivos de aprendizaje

Después de leer esta referencia, podrá:

- Distinguir la validación de tokens, la propiedad del estado y las comprobaciones del contenido de herramientas.
- Elegir qué secciones de la lista de verificación de seguridad se aplican a una revisión del servidor.

## Elija una ruta de revisión

Comience con la seguridad de tokens, manejadores de estado, amenazas específicas de IA y permisos
(secciones 1–4). Las secciones 5–12 cubren prácticas operativas y empresariales opcionales.
Para cada control, identifique el componente que lo aplica y la
evidencia que inspeccionaría; una lista de verificación por sí sola no asegura un servidor.

**Comprobación:** Si un solicitante presenta un token válido para un servidor diferente, ¿debería
este servidor aceptarlo? No. Un token debe ser emitido para este servidor y cumplir con sus
requisitos de autorización, incluido cualquier alcance requerido.

> **Importante:** Este documento refleja
> [Especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> y la
> [Mejores prácticas de seguridad MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Siga la [especificación de autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
y la [lista de verificación del modelo de solicitud actual](./README.md#secure-the-current-request-model).
Use el [ejemplo de autorización ejecutable](./samples/cimd-dcr-auth/README.md) para
practicar la validación de JWT por solicitud y los alcances específicos por operación.

## Límites actuales del protocolo

MCP `2026-07-28` es sin estado: no `initialize`, encabezados de sesión de protocolo, ni
flujo GET independiente. Descubra capacidades con `server/discover` y envíe
los campos reservados `_meta` con cada solicitud. En HTTP, refleje la versión,
el método y la operación nombrada en `MCP-Protocol-Version`, `Mcp-Method` y
`Mcp-Name`. Valide `Host` y la presencia de `Origin`.

Los resultados llevan `resultType`; mantenga privados los consejos de caché dependientes del solicitante y
reautorice las lecturas en caché. La entrada adicional utiliza MRTR, no solicitudes
iniciadas por el servidor de forma independiente. Vincule `requestState` protegidos por integridad al
solicitante, la operación original y el vencimiento; reautorice reintentos y haga cumplir
el uso único cuando sea necesario.

## 🏔️ Capacitación práctica en seguridad

Para experiencia práctica de implementación, recomendamos el **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)**: una expedición guiada integral para asegurar servidores MCP en Azure. El taller cubre todos los riesgos OWASP MCP Top 10 mediante una metodología de "vulnerable → explotar → corregir → validar".

Todas las prácticas en este documento se alinean con la **[Guía de seguridad OWASP MCP para Azure](https://microsoft.github.io/mcp-azure-security-guide/)** para orientación de implementación específica de Azure.

## Prácticas de seguridad esenciales para implementaciones MCP

El Model Context Protocol introduce desafíos de seguridad únicos que van más allá
de la seguridad de software tradicional. Estas prácticas abordan requisitos fundamentales
y amenazas específicas de MCP incluyendo la inyección de prompts, el envenenamiento de herramientas,
el secuestro de manejadores de estado, problemas de confused deputy, y el
vulnerabilidades de paso.

### **Requisitos de seguridad OBLIGATORIOS** 

**Requisitos críticos de la Especificación MCP:**

> **NO DEBEN**: Los servidores MCP **NO DEBEN** aceptar tokens que no hayan sido emitidos explícitamente para el servidor MCP
> 
> **DEBEN**: Los servidores MCP que implementen autorización **DEBEN** verificar TODAS las solicitudes entrantes
>  
> **NO DEBEN**: Los servidores MCP **NO DEBEN** tratar la posesión de un manejador de estado como autenticación
>
> **DEBEN**: Los servidores proxy MCP que usan un ID de cliente de terceros estático **DEBEN**
> obtener el consentimiento de cada cliente MCP antes de reenviar la autorización

---

## 1. **Seguridad de tokens y autenticación**

**Controles de autenticación y autorización:**
   - **Revisión rigurosa de autorización**: Realice auditorías exhaustivas de la lógica de autorización del servidor MCP para asegurar que solo los usuarios y clientes previstos puedan acceder a los recursos
   - **Integración con proveedores de identidad externos**: Utilice proveedores de identidad establecidos como Microsoft Entra ID en lugar de implementar autenticación personalizada
   - **Validación de audiencia de token**: Siempre verifique que los tokens fueron emitidos explícitamente para su servidor MCP - nunca acepte tokens de otro servidor
   - **Ciclo de vida adecuado de tokens**: Implemente rotación segura de tokens, políticas de expiración y prevenga ataques de repetición de tokens
   - **Descubrimiento de recursos**: Publique metadata RFC 9728 y un `resource_metadata`
     reto; incluya RFC 8707 `resource` en solicitudes de autorización y de tokens
   - **Vinculación del emisor**: Almacene registros y tokens indexados por emisor y
     vuelva a registrar con un servidor de autorización recién seleccionado

**Almacenamiento protegido de tokens:**
   - Utilice Azure Key Vault u otros almacenes de credenciales seguros para todos los secretos
   - Implemente cifrado para los tokens tanto en reposo como en tránsito
   - Implemente rotación regular de credenciales y monitoreo de accesos no autorizados

## 2. **Manejador de estado y seguridad de transporte**

**Prácticas seguras para el estado de la aplicación:**

- **Manejadores de estado opacos**: Utilice manejadores seguros y no determinísticos para
   el estado de la aplicación que abarca solicitudes
- **Vinculación específica por usuario**: Vincule los manejadores en el servidor al
   principal autenticado y rechace su reutilización entre usuarios
- **Gestión del ciclo de vida**: Haga expirar y revoque manejadores para limitar
   ventanas de vulnerabilidad
- **Autorización por solicitud**: Nunca trate un manejador de estado como autenticación;
   autorice cada solicitud que presente uno

**Seguridad en la capa de transporte:**

- Requiera HTTPS para transportes HTTP remotos en producción
- Utilice aislamiento de procesos y credenciales del entorno para servidores stdio locales
- Configure TLS moderno con rotación y validación adecuada de certificados

## 3. **Protección contra amenazas específicas de IA** 🤖

**Defensa contra inyección de prompts:**
   - **Microsoft Prompt Shields**: Despliegue AI Prompt Shields para detección avanzada y filtrado de instrucciones maliciosas
   - **Validación de entrada**: Valide los argumentos y aplique la autorización; la validación de entrada por sí sola no previene toda inyección de prompts ni ataques de confused deputy
   - **Límites de contenido**: Trate la salida de herramientas, el texto de recursos y los metadatos como
     datos no confiables. Delimitadores y clasificadores no son controles de autorización

**Prevención de envenenamiento de herramientas:**
   - **Validación de metadatos de herramientas**: Implemente verificaciones de integridad para definiciones de herramientas y supervise cambios inesperados
   - **Monitoreo dinámico de herramientas**: Supervise el comportamiento en tiempo de ejecución y configure alertas para patrones de ejecución inesperados
   - **Flujos de trabajo de aprobación**: Requiera la aprobación explícita del usuario para modificaciones de herramientas y cambios de capacidad

## 4. **Control de acceso y permisos**

**Principio de mínimo privilegio:**
   - Conceda a los servidores MCP solo los permisos mínimos necesarios para la funcionalidad prevista
   - Implemente control de acceso basado en roles (RBAC) con permisos detallados
   - Revisiones regulares de permisos y monitorización continua para la escalada de privilegios

**Controles de permisos en tiempo de ejecución:**
   - Aplique límites de recursos para prevenir ataques de agotamiento de recursos
   - Utilice aislamiento por contenedores para entornos de ejecución de herramientas  
   - Encierre el acceso al sistema de archivos tras la canonicalización y la resolución de enlaces simbólicos;
     los argumentos de ruta explícitos y las URIs de recursos no otorgan permiso
   - Implemente acceso justo a tiempo para funciones administrativas

## 5. **Seguridad de contenido y monitorización**

**Implementación de seguridad de contenido:**
   - **Integración con Azure Content Safety**: Utilice Azure Content Safety para detectar contenido dañino, intentos de jailbreak y violaciones de políticas
   - **Análisis del comportamiento**: Implemente monitorización del comportamiento en tiempo de ejecución para detectar anomalías en la ejecución del servidor MCP y herramientas
   - **Registro exhaustivo**: Registre todos los intentos de autenticación, invocaciones de herramientas y eventos de seguridad con almacenamiento seguro y a prueba de manipulaciones

**Monitorización continua:**
   - Alertas en tiempo real para patrones sospechosos e intentos de acceso no autorizados  
   - Integración con sistemas SIEM para la gestión centralizada de eventos de seguridad
   - Auditorías de seguridad regulares y pruebas de penetración de implementaciones MCP

## 6. **Seguridad de la cadena de suministro**

**Verificación de componentes:**
   - **Escaneo de dependencias**: Utilice escaneo automatizado de vulnerabilidades para todas las dependencias de software y componentes de IA
   - **Validación de procedencia**: Verifique el origen, las licencias y la integridad de modelos, orígenes de datos y servicios externos
   - **Paquetes firmados**: Utilice paquetes firmados criptográficamente y verifique firmas antes del despliegue

**Canal de desarrollo seguro:**
   - **GitHub Advanced Security**: Implemente escaneo de secretos, análisis de dependencias y análisis estático CodeQL
   - **Seguridad CI/CD**: Integre la validación de seguridad a lo largo de las canalizaciones automatizadas de despliegue
   - **Integridad de artefactos**: Implemente verificación criptográfica para artefactos y configuraciones desplegadas

## 7. **Seguridad OAuth y prevención de confused deputy**

**Implementación de OAuth 2.1:**

- **PKCE**: Utilice el flujo de código de autorización con **S256**
- **Registro de clientes**: Prefiera Documentos de metadatos de ID de cliente o
  pre-registro; utilice el Registro Dinámico de Clientes obsoleto solo como una
  solución de compatibilidad
- **Consentimiento explícito**: Los proxies MCP que usan un ID de cliente de terceros estático deben
  obtener el consentimiento de cada cliente MCP antes de reenviar la autorización
- **Validación de Redirect URI**: Exija verificaciones exactas del URI de redirección y del ID de cliente
- **Emisor de la respuesta**: Compare un RFC 9207 `iss` presente exactamente con el
  emisor validado registrado antes de redirigir, incluso si no fue anunciado.
  Rechace un `iss` ausente cuando se haya anunciado soporte, antes del intercambio de código
- **CIMD y discovery SSRF**: Valide la identidad de metadatos y los URIs de redirección.
  Restringa el egreso, las IP resueltas, redirecciones, cambios de DNS, tamaños de respuesta y
  tiempos de espera; no asuma que una URL HTTPS sea segura para recuperar

### Notas heredadas

[Roots, Sampling, Logging y DCR están obsoletos](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
no eliminados de esta revisión. Prefiera argumentos de ruta explícitos con una jaula,
APIs directas del proveedor, stderr/OpenTelemetry, y CIMD o pre-registro.
Si se conserva el registro de protocolo, establezca `io.modelcontextprotocol/logLevel` en
el `_meta` de cada solicitud; no use una configuración persistente de nivel de registro.

**Seguridad del proxy:**

- Prevenga la elusión de autorización mediante la explotación de ID de cliente estáticos
- Implemente flujos de trabajo de consentimiento adecuados para el acceso a APIs de terceros
- Supervise el robo de códigos de autorización y el acceso no autorizado a APIs

## 8. **Respuesta y recuperación ante incidentes**

**Capacidades de respuesta rápida:**
   - **Respuesta automatizada**: Implemente sistemas automatizados para rotación de credenciales y contención de amenazas
   - **Procedimientos de reversión**: Capacidad para revertir rápidamente a configuraciones y componentes conocidos como buenos
   - **Capacidades forenses**: Pistas de auditoría detalladas y registro para la investigación de incidentes

**Comunicación y coordinación:**
   - Procedimientos claros de escalamiento para incidentes de seguridad
   - Integración con equipos organizacionales de respuesta a incidentes
   - Simulaciones regulares de incidentes de seguridad y ejercicios de mesa

## 9. **Cumplimiento y gobernanza**

**Cumplimiento regulatorio:**
   - Asegúrese de que las implementaciones MCP cumplan los requisitos específicos de la industria (GDPR, HIPAA, SOC 2)
   - Implemente clasificación de datos y controles de privacidad para el procesamiento de datos de IA
   - Mantenga documentación completa para auditorías de cumplimiento

**Gestión de cambios:**
   - Procesos formales de revisión de seguridad para todas las modificaciones del sistema MCP
   - Control de versiones y flujos de trabajo de aprobación para cambios de configuración
   - Evaluaciones regulares de cumplimiento y análisis de brechas

## 10. **Controles de seguridad avanzados**

**Arquitectura Zero Trust:**
   - **Nunca confiar, siempre verificar**: Verificación continua de usuarios, dispositivos y conexiones
   - **Microsegmentación**: Controles de red granulares que aíslan componentes individuales de MCP
   - **Acceso condicional**: Controles de acceso basados en riesgo que se adaptan al contexto y comportamiento actuales

**Protección de aplicaciones en tiempo de ejecución:**
   - **Runtime Application Self-Protection (RASP)**: Despliegue técnicas RASP para detección de amenazas en tiempo real
   - **Monitoreo del rendimiento de la aplicación**: Supervise anomalías de rendimiento que puedan indicar ataques
   - **Políticas de seguridad dinámicas**: Implemente políticas de seguridad que se adapten según el panorama de amenazas actual

## 11. **Integración con el ecosistema de seguridad de Microsoft**

**Seguridad integral de Microsoft:**
   - **Microsoft Defender for Cloud**: Gestión de postura de seguridad en la nube para cargas de trabajo MCP
   - **Azure Sentinel**: Capacidades SIEM y SOAR nativas de la nube para detección avanzada de amenazas
   - **Microsoft Purview**: Gobernanza de datos y cumplimiento para flujos de trabajo de IA y orígenes de datos

**Gestión de identidad y acceso:**
   - **Microsoft Entra ID**: Gestión de identidad empresarial con políticas de acceso condicional
   - **Privileged Identity Management (PIM)**: Acceso just-in-time y flujos de trabajo de aprobación para funciones administrativas
   - **Identity Protection**: Acceso condicional basado en riesgo y respuesta automatizada a amenazas

## 12. **Evolución continua de la seguridad**

**Mantenerse al día:**
   - **Monitoreo de especificaciones**: Revisión regular de actualizaciones de la especificación MCP y cambios en la orientación de seguridad
   - **Inteligencia de amenazas**: Integración de feeds de amenazas específicos de IA e indicadores de compromiso
   - **Participación en la comunidad de seguridad**: Participación activa en la comunidad de seguridad MCP y programas de divulgación de vulnerabilidades

**Seguridad adaptativa:**
   - **Seguridad de aprendizaje automático**: Utilice detección de anomalías basada en ML para identificar patrones de ataque novedosos
   - **Analítica de seguridad predictiva**: Implemente modelos predictivos para la identificación proactiva de amenazas
   - **Automatización de seguridad**: Actualizaciones automáticas de políticas de seguridad basadas en inteligencia de amenazas y cambios en las especificaciones

---

## **Recursos críticos de seguridad**

### **Documentación oficial de MCP**
- [Especificación MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Mejores prácticas de seguridad de MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Especificación de autorización de MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Recursos de seguridad OWASP MCP**
- [Guía de seguridad OWASP MCP para Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Guía completa del Top 10 de OWASP MCP con implementación en Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Riesgos de seguridad oficiales de OWASP MCP
- [Taller MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Formación práctica en seguridad para MCP en Azure

### **Soluciones de seguridad de Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID Security](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Estándares de seguridad**
- [Buenas prácticas de seguridad de OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 para modelos de lenguaje a gran escala](https://genai.owasp.org/)
- [Marco de gestión de riesgos de IA de NIST](https://www.nist.gov/itl/ai-risk-management-framework)

### **Guías de implementación**
- [Gateway de autenticación MCP de Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID con servidores MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Aviso de seguridad:** Las prácticas de seguridad de MCP evolucionan rápidamente. Verifique siempre
> contra la [especificación MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
> y la [documentación oficial de seguridad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> antes de la implementación.

## Conclusión

La validación de tokens, las decisiones de acceso, las comprobaciones de propiedad del estado y la inspección de contenido
protegen diferentes límites. Ninguna reemplaza a las demás.

## Próximos pasos

- Anterior: [Referencia rápida de seguridad](./mcp-best-practices.md)
- Siguiente opcional: [Controles de seguridad MCP](./mcp-security-controls.md)
- Volver a: [Resumen del módulo de seguridad](./README.md)
- Continuar el recorrido principal: [Autenticación simple](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->