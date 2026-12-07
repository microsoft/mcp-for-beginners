# Controles de seguridad de MCP

Esta lección está dirigida a la [especificación de MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivel:** Referencia avanzada. **Tiempo estimado:** 40 minutos, sin contar la configuración.

**Requisitos previos:** Completa primero la [lección de seguridad](./README.md) y la
[referencia de mejores prácticas de seguridad](./mcp-security-best-practices.md).
La **audiencia** de un token identifica el servicio al que está destinado; un **alcance** especifica una
operación permitida. Los [términos avanzados](./README.md#terms-for-the-advanced-references)
definen los términos de OAuth y del modelo de solicitud que se usan a continuación. Los bloques YAML son
políticas ilustrativas, no configuraciones ejecutables.

## Objetivos de aprendizaje

Después de leer esta referencia, podrás:

- Relacionar una operación solicitada con los controles de autorización, estado y gestión de contenido.
- Identificar qué hace un control y qué aún requiere una verificación independiente.

## Usar los controles

Para una primera revisión, lee las secciones 1–4: autorización de solicitudes, tokens, estado
y contenido no confiable. Elige una operación real y registra quién la invoca, el
recurso, el permiso requerido y qué ocurre cuando falla la verificación.
Las secciones 5–9 abarcan controles adicionales de proxy, aislamiento, cadena de suministro y operaciones
para sistemas más complejos.

**Comprobación:** Una persona que invoca tiene un token válido y un identificador que pertenece a otro usuario.
¿Puede el servidor devolver los datos de ese usuario? No. Debe comprobar que la persona autenticada que
invoca está autorizada a usar ese identificador; que sea imposible adivinarlo no demuestra que sea su
propietario. No copies el YAML ilustrativo en una configuración de producción.

> **Estándar vigente:** Este documento refleja
> [la especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> y las
> [mejores prácticas de seguridad de MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) oficiales.

Usa los [requisitos de autorización vigentes](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
y la [lista de comprobación del modelo de solicitud y OAuth](./README.md#secure-the-current-request-model)
del módulo junto con estos controles. El [ejemplo de autorización](./samples/cimd-dcr-auth/README.md)
ejecutable usa SDK 2.4.0 con servicio HTTP exclusivamente moderno.

## Límites de las solicitudes

Autoriza cada POST de forma independiente. Exige los campos reservados por solicitud `_meta`
y los encabezados `MCP-Protocol-Version`, `Mcp-Method` y, cuando corresponda,
`Mcp-Name`. Valida `Host` y que `Origin` esté presente, incluso detrás de un
proxy; confía en los encabezados reenviados solo de un proxy explícitamente confiable.
No hay un protocolo de enlace de inicialización, un ID de sesión, un punto de conexión de eventos GET ni
una concesión de permisos para toda la sesión en MCP `2026-07-28`.

Usa `server/discover` para las capacidades. Mantén privados los resultados almacenados en caché que dependen
de quien invoca (`cacheScope: "private"`); `ttlMs` es una indicación de vigencia, no un permiso
para omitir la autorización. Los resultados usan `resultType`; los reintentos MRTR incluyen
`inputResponses` y `requestState` opaco, y requieren las mismas comprobaciones de autorización
que la llamada original. Protege el estado confidencial frente a alteraciones,
reutilización entre usuarios, caducidad y repetición.

El Model Context Protocol (MCP) ha madurado significativamente y cuenta con controles de seguridad mejorados que abordan tanto la seguridad de software tradicional como las amenazas específicas de la IA. Este documento ofrece controles de seguridad integrales para implementaciones seguras de MCP, alineados con el marco OWASP MCP Top 10.

## 🏔️ Formación práctica en seguridad

Para adquirir experiencia práctica en la implementación de seguridad, recomendamos el **[Taller MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)**: una expedición guiada integral para proteger servidores MCP en Azure mediante la metodología «vulnerar → explotar → corregir → validar».

Todos los controles de seguridad de este documento se alinean con la **[Guía de seguridad de OWASP MCP para Azure](https://microsoft.github.io/mcp-azure-security-guide/)**, que ofrece arquitecturas de referencia y orientación de implementación específica para Azure frente a los riesgos de OWASP MCP Top 10.

## **Requisitos de seguridad OBLIGATORIOS**

### **Prohibiciones críticas de la especificación de MCP:**

> **PROHIBIDO**: Los servidores MCP **NO DEBEN** aceptar tokens que no se hayan emitido explícitamente para el servidor MCP
>
> **PROHIBIDO**: Los servidores MCP **NO DEBEN** tratar la posesión de un identificador de estado como autenticación
>
> **OBLIGATORIO**: Los servidores MCP que implementen autorización **DEBEN** verificar TODAS las solicitudes entrantes
>
> **OBLIGATORIO**: Los servidores proxy MCP que usen un ID de cliente estático de terceros
> **DEBEN** obtener el consentimiento de cada cliente MCP antes de reenviar la autorización

---

## 1. **Controles de autenticación y autorización**

### **Integración con proveedores de identidad externos**

**La especificación de MCP `2026-07-28`** permite que los servidores MCP deleguen
la autenticación a proveedores de identidad externos. La autorización para los transportes
HTTP se evalúa por solicitud; en cambio, los servidores stdio locales obtienen las credenciales
de su entorno.

**Riesgo de OWASP MCP abordado**: [MCP07 - Autenticación y autorización insuficientes](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Beneficios de seguridad:**
1. **Reduce los riesgos de autenticación personalizada**: Evita implementar tú mismo un proveedor de identidad; el servidor aún debe validar los tokens y aplicar los permisos
2. **Seguridad de nivel empresarial**: Aprovecha proveedores de identidad establecidos como Microsoft Entra ID, con funciones de seguridad avanzadas
3. **Gestión centralizada de identidades**: Simplifica la gestión del ciclo de vida de los usuarios, el control de acceso y las auditorías de cumplimiento
4. **Autenticación multifactor**: Hereda las capacidades de MFA de los proveedores de identidad empresariales
5. **Políticas de acceso condicional**: Se beneficia de controles de acceso basados en riesgos y de la autenticación adaptativa

**Requisitos de implementación:**
- **Registro de clientes**: Prefiere los documentos de metadatos del ID de cliente o el
  prerregistro; usa el registro dinámico de clientes obsoleto solo por motivos de
  compatibilidad
- **Validación de la audiencia del token**: Verifica que todos los tokens se hayan emitido explícitamente para el servidor MCP
- **Verificación del emisor**: Valida que el emisor del token coincida con el proveedor de identidad esperado
- **Verificación de la firma**: Validación criptográfica de la integridad del token
- **Aplicación de la caducidad**: Aplicación estricta de los límites de vigencia del token
- **Validación de alcances**: Asegúrate de que los tokens contengan los permisos adecuados para las operaciones solicitadas
- **Descubrimiento**: Publica metadatos de recursos protegidos de RFC 9728 y anuncia su
  URL en `WWW-Authenticate`; descubre los metadatos del servidor de autorización desde el
  recurso, no desde un token no verificado
- **Flujo de código de autorización**: Exige PKCE **S256**, URI de redireccionamiento exactas y
  `resource` de RFC 8707 tanto en las solicitudes de autorización como en las de token
- **Emisor de la respuesta**: Compara exactamente el `iss` de RFC 9207, si está presente, con el emisor
  registrado antes de redirigir, incluso si no se anunció; rechaza su ausencia
  antes de intercambiar un código cuando el servidor anunció que admite esta función
- **Vinculación de credenciales**: Almacena los registros y los tokens vinculados al emisor;
  obtén un registro nuevo al cambiar de servidor de autorización
- **Obtención de metadatos**: Aplica listas de permitidos de salida de CIMD/OAuth, validación de
  direcciones resueltas, nueva validación de redireccionamientos y límites de tamaño y tiempo para prevenir SSRF

### **Seguridad de la lógica de autorización**

**Controles críticos:**
- **Auditorías exhaustivas de autorización**: Revisiones de seguridad periódicas de todos los puntos donde se toman decisiones de autorización
- **Valores predeterminados seguros ante fallos**: Deniega el acceso cuando la lógica de autorización no puede tomar una decisión definitiva
- **Límites de permisos**: Separación clara entre los distintos niveles de privilegios y el acceso a recursos
- **Registro de auditoría**: Registro completo de todas las decisiones de autorización para la supervisión de seguridad
- **Revisiones periódicas de acceso**: Validación periódica de los permisos de usuario y las asignaciones de privilegios

## 2. **Seguridad de tokens y controles contra el reenvío**

**Riesgo de OWASP MCP abordado**: [MCP01 - Gestión incorrecta de tokens y exposición de secretos](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Prevención del reenvío de tokens**

**El reenvío de tokens está expresamente prohibido** en la especificación de autorización de MCP debido a graves riesgos de seguridad:

**Riesgos de seguridad abordados:**
- **Elusión de controles**: Omite controles de seguridad esenciales como la limitación de frecuencia, la validación de solicitudes y la supervisión del tráfico
- **Riesgo para la rendición de cuentas**: Puede ocultar qué cliente e intermediario realizaron una acción, lo que dificulta las auditorías y la investigación de incidentes
- **Exfiltración mediante proxy**: Permite a actores maliciosos usar servidores como proxies para acceder a datos sin autorización
- **Infracciones de los límites de confianza**: Rompe las suposiciones de confianza de los servicios posteriores sobre el origen de los tokens
- **Movimiento lateral**: Los tokens comprometidos en varios servicios permiten ampliar el alcance de los ataques

**Controles de implementación:**
```yaml
Token Validation Requirements:
  audience_validation: MANDATORY
  issuer_verification: MANDATORY  
  signature_check: MANDATORY
  expiration_enforcement: MANDATORY
  scope_validation: MANDATORY
  
Token Lifecycle Management:
  rotation_frequency: "Short-lived tokens preferred"
  secure_storage: "Azure Key Vault or equivalent"
  transmission_security: "TLS 1.3 minimum"
  replay_protection: "Implemented via nonce/timestamp"
```

### **Patrones seguros de gestión de tokens**

**Prácticas recomendadas:**
- **Tokens de corta duración**: Reduce la ventana de exposición mediante una rotación frecuente de tokens
- **Emisión justo a tiempo**: Emite tokens solo cuando se necesiten para operaciones específicas
- **Almacenamiento seguro**: Usa módulos de seguridad de hardware (HSM) o almacenes de claves seguros
- **Vinculación de tokens**: Valida la audiencia y el emisor del token para el recurso MCP,
  el cliente y la operación previstos
- **Supervisión y alertas**: Detección en tiempo real del uso indebido de tokens o de patrones de acceso no autorizado

## 3. **Controles de seguridad del estado de la aplicación**

### **Prevención del secuestro de identificadores de estado**

**Vectores de ataque abordados:**
- **Adivinación de identificadores**: Los identificadores predecibles exponen el estado de otra persona que invoca
- **Reutilización entre usuarios**: Se usa un identificador robado con una identidad diferente
- **Autorización implícita**: La posesión de un identificador se trata erróneamente como
  prueba de acceso

**Controles de identificadores de estado:**

```yaml
State Handle Generation:
  randomness_source: "Cryptographically secure RNG"
  entropy_bits: 128 # Minimum recommended
  format: "Base64url encoded"
  predictability: "MUST be non-deterministic"

State Binding:
  user_binding: "Bind server-side to the authenticated principal"
  authorization: "Recheck on every request"
  client_input: "Never trust a client-supplied user ID"
  
State Lifecycle:
  expiration: "Configurable timeout policies"
  rotation: "After privilege escalation events"
  invalidation: "Immediate on security events"
  cleanup: "Automated expired state removal"
```

**Seguridad del transporte:**
- **Aplicación de HTTPS**: Exige HTTPS para los transportes HTTP remotos
- **Gestión de credenciales**: Envía y valida la autorización en cada solicitud HTTP
- **Aislamiento de stdio**: Protege los servidores stdio locales mediante el aislamiento de procesos y
  controles de credenciales del entorno

### **Consideraciones sobre estado con y sin estado**

MCP `2026-07-28` no tiene estado en la capa de protocolo. Aun así, las aplicaciones pueden
mantener el estado devolviendo un identificador explícito desde una llamada a una herramienta y aceptándolo
como argumento normal en llamadas posteriores.

- Almacena el estado de forma independiente de cualquier conexión de transporte.
- Vincula los identificadores de estado a la entidad autenticada en el servidor.
- Trata un identificador como un nombre, no como una credencial al portador.
- Define el comportamiento de caducidad y recuperación para los identificadores obsoletos.

## 4. **Controles de seguridad específicos de la IA**

**Riesgos de OWASP MCP abordados**:
- [MCP06 - Subversión del flujo de intención](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - Envenenamiento de herramientas](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - Inyección y ejecución de comandos](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Defensa contra la inyección de instrucciones**

**Integración de Prompt Shields de Microsoft:**
```yaml
Detection Mechanisms:
  - "Advanced ML-based instruction detection"
  - "Contextual analysis of external content"
  - "Real-time threat pattern recognition"
  
Protection Techniques:
  - "Spotlighting trusted vs untrusted content"
  - "Delimiter systems for content boundaries"  
  - "Data marking for content source identification"
  
Integration Points:
  - "Azure Content Safety service"
  - "Real-time content filtering"
  - "Threat intelligence updates"
```

**Controles de implementación:**

- **Validación de entradas**: Aplica esquemas y restricciones empresariales a los argumentos;
  trata los resultados de herramientas, el contenido recuperado y los metadatos como datos no confiables, nunca
  como instrucciones ni como autoridad
- **Definición de límites del contenido**: Separación clara entre las instrucciones del sistema y el contenido del usuario
- **Jerarquía de instrucciones**: Reglas adecuadas de precedencia para instrucciones en conflicto
- **Supervisión de resultados**: Detección de resultados potencialmente dañinos o manipulados

### **Prevención del envenenamiento de herramientas**

**Marco de seguridad de herramientas:**
```yaml
Tool Definition Protection:
  validation:
    - "Schema validation against expected formats"
    - "Content analysis for malicious instructions" 
    - "Parameter injection detection"
    - "Hidden instruction identification"
  
  integrity_verification:
    - "Cryptographic hashing of tool definitions"
    - "Digital signatures for tool packages"
    - "Version control with change auditing"
    - "Tamper detection mechanisms"
  
  monitoring:
    - "Real-time change detection"
    - "Behavioral analysis of tool usage"
    - "Anomaly detection for execution patterns"
    - "Automated alerting for suspicious modifications"
```

**Gestión dinámica de herramientas:**
- **Flujos de aprobación**: Consentimiento explícito del usuario para las modificaciones de herramientas
- **Capacidad de reversión**: Posibilidad de volver a versiones anteriores de las herramientas
- **Auditoría de cambios**: Historial completo de las modificaciones de las definiciones de herramientas
- **Evaluación de riesgos**: Evaluación automatizada de la postura de seguridad de las herramientas

## 5. **Prevención de ataques de agente delegado confuso**

### **Seguridad de proxies OAuth**

**Controles de prevención de ataques:**
```yaml
Client Registration:
  preferred_methods:
    - "Pre-registration when client and server have an existing relationship"
    - "Client ID Metadata Documents for clients without prior registration"
  compatibility_fallback:
    - "Dynamic Client Registration only when CIMD is unavailable"
    - "Consent bypass prevention mechanisms"  
    - "Cookie-based consent validation"
    - "Redirect URI strict validation"
    
  authorization_flow:
    - "PKCE implementation (OAuth 2.1)"
    - "State parameter validation"
    - "Authorization code binding"
    - "Nonce verification for ID tokens"
```

**Requisitos de implementación:**
- **Registro de clientes**: Prefiere el prerregistro o los documentos de metadatos del
  ID de cliente; trata el registro dinámico de clientes como una alternativa para compatibilidad
- **Verificación del consentimiento del usuario**: Los proxies MCP que usen un ID de cliente
  estático de terceros deben obtener el consentimiento para cada cliente antes de reenviar la autorización
- **Validación de URI de redireccionamiento**: Validación estricta de los destinos de redireccionamiento mediante una lista de permitidos
- **Protección de códigos de autorización**: Códigos de corta duración con aplicación de un solo uso
- **Verificación de la identidad del cliente**: Validación sólida de las credenciales y los metadatos del cliente

## 6. **Seguridad de ejecución de herramientas**

### **Entornos aislados y aislamiento**

**Aislamiento basado en contenedores:**
```yaml
Execution Environment:
  containerization: "Docker/Podman with security profiles"
  resource_limits:
    cpu: "Configurable CPU quotas"
    memory: "Memory usage restrictions"
    disk: "Storage access limitations"
    network: "Network policy enforcement"
  
  privilege_restrictions:
    user_context: "Non-root execution mandatory"
    capability_dropping: "Remove unnecessary Linux capabilities"
    syscall_filtering: "Seccomp profiles for syscall restriction"
    filesystem: "Read-only root with minimal writable areas"
```

**Aislamiento de procesos:**
- **Contextos de proceso separados**: Cada ejecución de herramienta en un espacio de proceso aislado
- **Comunicación entre procesos**: Mecanismos IPC seguros con validación
- **Supervisión de procesos**: Análisis del comportamiento en tiempo de ejecución y detección de anomalías
- **Aplicación de límites de recursos**: Límites estrictos de CPU, memoria y operaciones de E/S

### **Implementación del mínimo privilegio**

**Gestión de permisos:**
```yaml
Access Control:
  file_system:
    - "Minimal required directory access"
    - "Canonicalize paths and enforce a filesystem jail, including symlinks"
    - "Read-only access where possible"
    - "Temporary file cleanup automation"
    
  network_access:
    - "Explicit allowlist for external connections"
    - "DNS resolution restrictions" 
    - "Port access limitations"
    - "SSL/TLS certificate validation"
  
  system_resources:
    - "No administrative privilege elevation"
    - "Limited system call access"
    - "No hardware device access"
    - "Restricted environment variable access"
```

## 7. **Controles de seguridad de la cadena de suministro**

**Riesgo de OWASP MCP abordado**: [MCP04 - Ataques a la cadena de suministro de software y manipulación de dependencias](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Verificación de dependencias**

**Seguridad integral de los componentes:**
```yaml
Software Dependencies:
  scanning: 
    - "Automated vulnerability scanning (GitHub Advanced Security)"
    - "License compliance verification"
    - "Known vulnerability database checks"
    - "Malware detection and analysis"
  
  verification:
    - "Package signature verification"
    - "Checksum validation"
    - "Provenance attestation"
    - "Software Bill of Materials (SBOM)"

AI Components:
  model_verification:
    - "Model provenance validation"
    - "Training data source verification" 
    - "Model behavior testing"
    - "Adversarial robustness assessment"
  
  service_validation:
    - "Third-party API security assessment"
    - "Service level agreement review"
    - "Data handling compliance verification"
    - "Incident response capability evaluation"
```

### **Supervisión continua**

**Detección de amenazas a la cadena de suministro:**
- **Supervisión del estado de las dependencias**: Evaluación continua de todas las dependencias para detectar problemas de seguridad
- **Integración de inteligencia sobre amenazas**: Actualizaciones en tiempo real sobre amenazas emergentes a la cadena de suministro
- **Análisis del comportamiento**: Detección de comportamientos inusuales en componentes externos
- **Respuesta automatizada**: Contención inmediata de los componentes comprometidos

## 8. **Controles de supervisión y detección**

**Riesgo de OWASP MCP abordado**: [MCP08 - Falta de auditoría y telemetría](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Gestión de eventos e información de seguridad (SIEM)**

**Estrategia integral de registro:**
```yaml
Authentication Events:
  - "All authentication attempts (success/failure)"
  - "Token issuance and validation events"
  - "Application state handle creation, expiry, and revocation"
  - "Authorization decisions and policy evaluations"

Tool Execution:
  - "Tool name and authorization outcome, with sensitive parameters redacted"
  - "Execution duration and resource usage"
  - "Content analysis outcome without raw sensitive output"
  - "Error conditions and exception handling"

Security Events:
  - "Potential prompt injection attempts"
  - "Tool poisoning detection events"
  - "Cross-principal state handle use"
  - "Unusual access patterns and anomalies"
```

### **Detección de amenazas en tiempo real**

**Análisis del comportamiento:**
- **Análisis del comportamiento de usuarios (UBA)**: Detección de patrones inusuales de acceso de usuarios
- **Análisis del comportamiento de entidades (EBA)**: Supervisión del comportamiento de los servidores y las herramientas de MCP
- **Detección de anomalías mediante aprendizaje automático**: Identificación de amenazas de seguridad mediante IA
- **Correlación de inteligencia sobre amenazas**: Comparación de las actividades observadas con patrones de ataque conocidos

## 9. **Respuesta a incidentes y recuperación**

### **Capacidades de respuesta automatizada**

**Acciones de respuesta inmediata:**
```yaml
Threat Containment:
  access_containment:
    - "Revoke affected credentials and application state handles"
    - "Account lockout procedures"
    - "Access privilege revocation"
  
  system_isolation:
    - "Network segmentation activation"
    - "Service isolation protocols"
    - "Communication channel restriction"

Recovery Procedures:
  credential_rotation:
    - "Automated token refresh"
    - "API key regeneration"
    - "Certificate renewal"
  
  system_restoration:
    - "Clean state restoration"
    - "Configuration rollback"
    - "Service restart procedures"
```

### **Capacidades forenses**

**Asistencia en la investigación:**
- **Preservación del registro de auditoría**: Registro inmutable con integridad criptográfica
- **Recopilación de pruebas**: Recopilación automatizada de artefactos de seguridad pertinentes
- **Reconstrucción de la cronología**: Secuencia detallada de eventos que condujeron a incidentes de seguridad
- **Evaluación del impacto**: Evaluación del alcance de la vulneración y la exposición de datos

## **Principios clave de la arquitectura de seguridad**

### **Defensa en profundidad**
- **Múltiples capas de seguridad**: Ningún punto único de falla en la arquitectura de seguridad
- **Controles redundantes**: Medidas de seguridad superpuestas para funciones críticas
- **Mecanismos a prueba de fallos**: Configuración segura predeterminada cuando los sistemas encuentran errores o ataques

### **Implementación de confianza cero**
- **Nunca confiar, siempre verificar**: Validación continua de todas las entidades y solicitudes
- **Principio de privilegio mínimo**: Derechos de acceso mínimos para todos los componentes
- **Microsegmentación**: Controles granulares de red y acceso

### **Evolución continua de la seguridad**
- **Adaptación al panorama de amenazas**: Actualizaciones periódicas para abordar las amenazas emergentes
- **Eficacia de los controles de seguridad**: Evaluación y mejora continua de los controles
- **Cumplimiento de las especificaciones**: Alineación con los estándares de seguridad de MCP en evolución

---

## **Recursos de implementación**

### **Documentación oficial de MCP**
- [Especificación de MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Prácticas recomendadas de seguridad de MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Especificación de autorización de MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Recursos de seguridad de OWASP MCP**
- [Guía de seguridad de OWASP MCP para Azure](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 integral con implementación en Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Riesgos de seguridad oficiales de OWASP MCP
- [Taller de la cumbre de seguridad de MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Capacitación práctica sobre seguridad de MCP en Azure

### **Soluciones de seguridad de Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Estándares de seguridad**
- [Prácticas recomendadas de seguridad de OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 para modelos de lenguaje grandes](https://genai.owasp.org/)
- [Marco de ciberseguridad del NIST](https://www.nist.gov/cyberframework)

---

> **Importante:** Estos controles de seguridad reflejan la especificación de MCP
> `2026-07-28`. Verifica siempre la información en la
> [documentación oficial actual](https://modelcontextprotocol.io/specification/2026-07-28/)
> ya que los estándares siguen evolucionando.

## Conclusión

Elige controles para cada límite de confianza y, luego, verifica la implementación;
las listas de políticas de ejemplo no sustituyen la aplicación de los controles.

## Qué sigue

- Anterior: [Prácticas recomendadas de seguridad de MCP](./mcp-security-best-practices.md)
- Volver a: [Lección de seguridad](./README.md)
- Continuar el recorrido principal: [Autenticación simple](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->