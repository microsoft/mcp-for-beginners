# Contrôles de sécurité MCP

Cette leçon cible la [spécification MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau :** Référence avancée. **Durée estimée :** 40 minutes, hors configuration.

**Prérequis :** Terminer la [leçon sur la sécurité](./README.md) et la
[référence des bonnes pratiques en sécurité](./mcp-security-best-practices.md) d'abord.
L'**audience** d'un jeton identifie le service visé ; une **scope** désigne une
opération autorisée. Les [termes avancés](./README.md#terms-for-the-advanced-references)
définissent les termes OAuth et du modèle de requête utilisés ci-dessous. Les blocs YAML sont
des politiques illustratives, pas une configuration exécutable.

## Objectifs d'apprentissage

Après avoir lu cette référence, vous serez capable de :

- Associer une opération demandée aux contrôles d'autorisation, d'état et de gestion de contenu.
- Identifier ce que fait un contrôle et ce qui nécessite encore une vérification indépendante.

## Utiliser les contrôles

Pour une première lecture, lisez les sections 1–4 : autorisation de requête, jetons, état,
et contenu non fiable. Choisissez une opération réelle et notez l'appelant, la
ressource, la permission requise et ce qui se passe en cas d'échec de la vérification.
Les sections 5–9 couvrent des contrôles supplémentaires pour les proxies, l'isolation, la chaîne d'approvisionnement et les opérations
pour les systèmes plus complexes.

**Vérification :** Un appelant possède un jeton valide et un handle appartenant à un autre utilisateur.
Le serveur peut-il renvoyer les données de cet utilisateur ? Non. Il doit vérifier que l'appelant authentifié
est autorisé à utiliser ce handle ; un handle difficile à deviner n'est pas une preuve de
propriété. Ne copiez pas le YAML illustratif dans une configuration de production.

> **Norme actuelle :** Ce document reflète
> [Spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> et la
> [Meilleures pratiques de sécurité MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Utilisez les [exigences d'autorisation actuelles](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
et la [liste de contrôle du modèle de requête et OAuth](./README.md#secure-the-current-request-model)
en parallèle de ces contrôles. L'[exemple d'autorisation exécutable](./samples/cimd-dcr-auth/README.md)
utilise le SDK 2.4.0 avec un service HTTP moderne uniquement.

## Limites des requêtes

Autorisez chaque POST indépendamment. Exigez le `_meta` réservé par requête
champs et les `MCP-Protocol-Version`, `Mcp-Method` correspondants, ainsi que les
`Mcp-Name` en-têtes applicables. Validez `Host` et la présence de `Origin`, y compris derrière un
proxy ; faites confiance aux en-têtes transmis uniquement lorsqu'ils proviennent d'un proxy explicitement approuvé.
Il n'y a pas de poignée de main d'initialisation, d'identifiant de session, d'endpoint d'événement GET, ni de
octroi de permission au niveau de la session dans MCP `2026-07-28`.

Utilisez `server/discover` pour les capacités. Gardez les résultats en cache dépendant de l'appelant
privés (`cacheScope: "private"`) ; `ttlMs` est un indice de fraîcheur, pas l'autorisation
de contourner l'autorisation. Les résultats utilisent `resultType` ; les nouvelles tentatives MRTR transportent
`inputResponses` et `requestState` opaque et nécessitent les mêmes vérifications d'autorisation
que l'appel initial. Protégez l'état sensible contre la falsification,
la réutilisation entre utilisateurs, l'expiration et la répétition.

Le Model Context Protocol (MCP) a considérablement mûri avec des contrôles de sécurité renforcés abordant à la fois la sécurité logicielle traditionnelle et les menaces spécifiques à l'IA. Ce document fournit des contrôles de sécurité complets pour des implémentations MCP sécurisées, alignés sur le cadre OWASP MCP Top 10.

## 🏔️ Formation pratique en sécurité

Pour une expérience pratique d'implémentation de sécurité, nous recommandons l'**[Atelier MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - une expédition guidée complète pour sécuriser les serveurs MCP dans Azure en utilisant une méthodologie « vulnérable → exploitation → correction → validation ».

Tous les contrôles de sécurité de ce document sont conformes au **[Guide de sécurité OWASP MCP pour Azure](https://microsoft.github.io/mcp-azure-security-guide/)**, qui fournit des architectures de référence et des conseils d'implémentation spécifiques à Azure pour les risques OWASP MCP Top 10.

## **Exigences de sécurité OBLIGATOIRES**

### **Interdictions critiques de la spécification MCP :**

> **INTERDIT** : les serveurs MCP **NE DOIVENT PAS** accepter des jetons qui n'ont pas été explicitement émis pour le serveur MCP
>
> **INTERDIT** : les serveurs MCP **NE DOIVENT PAS** considérer la possession d'un handle d'état comme une authentification
>
> **EXIGÉ** : les serveurs MCP implémentant l'autorisation **DOIVENT** vérifier TOUTES les requêtes entrantes
>
> **OBLIGATOIRE** : les serveurs proxy MCP utilisant un client ID tiers statique
> **DOIVENT** obtenir le consentement pour chaque client MCP avant de transmettre l'autorisation

---

## 1. **Contrôles d'authentification et d'autorisation**

### **Intégration d'un fournisseur d'identité externe**

**Spécification MCP `2026-07-28`** permet aux serveurs MCP de déléguer
l'authentification à des fournisseurs d'identité externes. L'autorisation pour les transports HTTP
est évaluée par requête ; les serveurs stdio locaux obtiennent des identifiants
depuis leur environnement à la place.

**Risque OWASP MCP abordé** : [MCP07 - Authentification & Autorisation insuffisantes](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Avantages en matière de sécurité :**
1. **Réduit les risques liés à l'authentification personnalisée** : Évite d'implémenter vous-même un fournisseur d'identité ; votre serveur doit néanmoins valider les jetons et appliquer les permissions
2. **Sécurité de niveau entreprise** : Tire parti de fournisseurs d'identité établis comme Microsoft Entra ID avec des fonctionnalités de sécurité avancées
3. **Gestion centralisée des identités** : Simplifie la gestion du cycle de vie des utilisateurs, le contrôle d'accès et l'audit de conformité
4. **Authentification multifacteur** : Hérite des capacités MFA des fournisseurs d'identité d'entreprise
5. **Politiques d'accès conditionnel** : Bénéficie de contrôles d'accès basés sur le risque et d'une authentification adaptative

**Exigences de mise en œuvre :**
- **Enregistrement du client** : Préférer Client ID Metadata Documents ou
  le pré-enregistrement ; n'utiliser l'enregistrement dynamique de client obsolète que pour
  compatibilité
- **Validation de l'audience du jeton** : Vérifier que tous les jetons sont explicitement émis pour le serveur MCP
- **Vérification de l'émetteur** : Valider que l'émetteur du jeton correspond au fournisseur d'identité attendu
- **Vérification de la signature** : Validation cryptographique de l'intégrité du jeton
- **Application des expirations** : Application stricte des limites de durée de vie des jetons
- **Validation des scopes** : S'assurer que les jetons contiennent les permissions appropriées pour les opérations demandées
- **Découverte** : Publier les Protected Resource Metadata RFC 9728 et annoncer son
  URL dans `WWW-Authenticate` ; découvrir les métadonnées du serveur d'autorisation à partir de la
  ressource, et non à partir d'un jeton non vérifié
- **Flux de code d'autorisation** : Exiger PKCE **S256**, des URI de redirection exactes, et
  RFC 8707 `resource` à la fois dans les requêtes d'autorisation et de jeton
- **Émetteur de la réponse** : Comparer une RFC 9207 `iss` présente exactement à l'émetteur
  enregistré avant la redirection, même sans annonce ; rejeter son absence
  lorsque le serveur a annoncé la prise en charge, avant d'échanger un code
- **Association des identifiants** : Stocker les enregistrements et les jetons indexés par émetteur ;
  obtenir un nouvel enregistrement lors du changement de serveurs d'autorisation
- **Récupération des métadonnées** : Appliquer des allowlists de sortie CIMD/OAuth, la validation des adresses résolues,
  la re-validation des redirections, et des limites de taille/temps pour prévenir les SSRF

### **Sécurité de la logique d'autorisation**

**Contrôles critiques :**
- **Audits d'autorisation complets** : Revues de sécurité régulières de tous les points de décision d'autorisation
- **Valeurs par défaut sûres (fail-safe)** : Refuser l'accès lorsque la logique d'autorisation ne peut pas prendre une décision définitive
- **Frontières de permission** : Séparation claire entre les différents niveaux de privilège et l'accès aux ressources
- **Journalisation d'audit** : Enregistrement complet de toutes les décisions d'autorisation pour la surveillance de sécurité
- **Relectures d'accès régulières** : Validation périodique des permissions des utilisateurs et des assignations de privilèges

## 2. **Sécurité des jetons & Contrôles anti-passthrough**

**Risque OWASP MCP abordé** : [MCP01 - Mauvaise gestion des jetons & Exposition de secrets](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Prévention du passage direct de jetons (Token Passthrough)**

**Le passthrough de jetons est explicitement interdit** dans la spécification d'autorisation MCP en raison de risques de sécurité critiques :

**Risques de sécurité abordés :**
- **Contournement des contrôles** : Permet de contourner des contrôles de sécurité essentiels tels que la limitation de débit, la validation des requêtes et la surveillance du trafic
- **Risque de traçabilité** : Peut obscurcir quel client et intermédiaire ont exécuté une action, rendant l'audit et l'enquête sur les incidents plus difficiles
- **Exfiltration via proxy** : Permet aux acteurs malveillants d'utiliser des serveurs comme proxy pour un accès non autorisé aux données
- **Violations des frontières de confiance** : Rompt les hypothèses de confiance des services en aval concernant l'origine des jetons
- **Mouvement latéral** : Des jetons compromis à travers plusieurs services permettent une expansion plus large des attaques

**Contrôles de mise en œuvre :**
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

### **Modèles de gestion sécurisée des jetons**

**Meilleures pratiques :**
- **Jetons de courte durée** : Minimiser la fenêtre d'exposition avec une rotation fréquente des jetons
- **Émission Juste-à-Temps** : Émettre des jetons uniquement lorsque nécessaire pour des opérations spécifiques
- **Stockage sécurisé** : Utiliser des modules de sécurité matériels (HSM) ou des coffres de clés sécurisés
- **Association de jeton (Token Binding)** : Valider l'audience et l'émetteur du jeton pour le MCP prévu
  (ressource, client et opération)
- **Surveillance & Alerting** : Détection en temps réel des usages abusifs de jetons ou des schémas d'accès non autorisés

## 3. **Contrôles de sécurité de l'état de l'application**

### **Prévention du détournement de handle d'état**

**Vecteurs d'attaque abordés :**
- **Deviner un handle** : Des identifiants prévisibles exposent l'état d'un autre appelant
- **Réutilisation inter-utilisateurs** : Un handle volé est utilisé avec une identité différente
- **Autorisation implicite** : La possession d'un handle est incorrectement considérée comme
  une preuve d'accès

**Contrôles des handles d'état :**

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

**Sécurité des transports :**
- **Exigence HTTPS** : Exiger HTTPS pour les transports HTTP distants
- **Gestion des identifiants** : Envoyer et valider l'autorisation à chaque requête HTTP
- **Isolation stdio** : Protéger les serveurs stdio locaux par l'isolation des processus et
  des contrôles d'identifiants d'environnement

### **Considérations avec état vs sans état**

MCP `2026-07-28` est sans état au niveau du protocole. Les applications peuvent toutefois
maintenir un état en retournant un handle explicite d'un appel d'outil et en l'acceptant
comme argument ordinaire lors d'appels ultérieurs.

- Stocker l'état indépendamment de toute connexion de transport unique.
- Lier les handles d'état au principal authentifié côté serveur.
- Traiter un handle comme un nom, et non comme un justificatif porteur.
- Définir le comportement d'expiration et de récupération pour les handles obsolètes.

## 4. **Contrôles de sécurité spécifiques à l'IA**

**Risques OWASP MCP abordés** :
- [MCP06 - Subversion du flux d'intention](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - Empoisonnement d'outil](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - Injection de commandes & Exécution](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Défense contre l'injection de prompt**

**Intégration Microsoft Prompt Shields :**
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

**Contrôles de mise en œuvre :**

- **Validation des entrées** : Appliquer des schémas et des contraintes métier sur les arguments ;
  traiter la sortie des outils, le contenu récupéré et les métadonnées comme des données non fiables, jamais
  comme des instructions ou une autorité
- **Définition des frontières de contenu** : Séparation claire entre les instructions système et le contenu utilisateur
- **Hiérarchie des instructions** : Règles de priorité appropriées pour les instructions en conflit
- **Surveillance des sorties** : Détection des sorties potentiellement dangereuses ou manipulées

### **Prévention de l'empoisonnement d'outil**

**Cadre de sécurité des outils :**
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

**Gestion dynamique des outils :**
- **Flux d'approbation** : Consentement explicite de l'utilisateur pour les modifications d'outils
- **Capacités de retour arrière** : Possibilité de revenir à des versions précédentes des outils
- **Audit des modifications** : Historique complet des modifications de définition des outils
- **Évaluation des risques** : Évaluation automatisée de la posture de sécurité des outils

## 5. **Prévention des attaques du délégué confus (Confused Deputy)**

### **Sécurité du proxy OAuth**

**Contrôles de prévention des attaques :**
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

**Exigences de mise en œuvre :**
- **Enregistrement du client** : Préférer le pré-enregistrement ou Client ID Metadata
  Documents ; traiter l'enregistrement dynamique de client comme une solution de compatibilité de secours
- **Vérification du consentement utilisateur** : Les proxies MCP utilisant un ID client tiers statique
  doivent obtenir un consentement par client avant de transmettre l'autorisation
- **Validation des URI de redirection** : Validation stricte basée sur une liste blanche des destinations de redirection
- **Protection des codes d'autorisation** : Codes de courte durée avec application à usage unique
- **Vérification de l'identité du client** : Validation robuste des identifiants et métadonnées du client

## 6. **Sécurité d'exécution des outils**

### **Bac à sable et isolation**

**Isolation basée sur des conteneurs :**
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

**Isolation des processus :**
- **Contexte de processus séparés** : Chaque exécution d'outil dans un espace de processus isolé
- **Communication inter-processus** : Mécanismes IPC sécurisés avec validation
- **Surveillance des processus** : Analyse du comportement à l'exécution et détection d'anomalies
- **Application des ressources** : Limites strictes sur le CPU, la mémoire et les opérations d'E/S

### **Implémentation du principe du moindre privilège**

**Gestion des permissions :**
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

## 7. **Contrôles de sécurité de la chaîne d'approvisionnement**

**Risque OWASP MCP abordé** : [MCP04 - Attaques contre la chaîne d'approvisionnement logicielle & Altération des dépendances](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Vérification des dépendances**

**Sécurité complète des composants :**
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

### **Surveillance continue**

**Détection des menaces sur la chaîne d'approvisionnement :**
- **Surveillance de la santé des dépendances** : Évaluation continue de toutes les dépendances pour les problèmes de sécurité
- **Intégration du renseignement sur les menaces** : Mises à jour en temps réel sur les menaces émergentes de la chaîne d'approvisionnement
- **Analyse comportementale** : Détection de comportements inhabituels dans les composants externes
- **Réponse automatisée** : Confinement immédiat des composants compromis

## 8. **Contrôles de surveillance & détection**

**Risque OWASP MCP abordé** : [MCP08 - Manque d'audit et de télémétrie](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Informations et gestion des événements de sécurité (SIEM)**

**Stratégie de journalisation complète:** 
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

### **Détection des menaces en temps réel**

**Analyse comportementale:**
- **Analyse du comportement des utilisateurs (UBA)**: Détection de schémas d'accès utilisateur inhabituels
- **Analyse du comportement des entités (EBA)**: Surveillance du comportement des serveurs et outils MCP
- **Détection d'anomalies par apprentissage automatique**: Identification des menaces de sécurité assistée par IA
- **Corrélation du renseignement sur les menaces**: Mise en correspondance des activités observées avec des schémas d'attaque connus

## 9. **Réponse aux incidents et récupération**

### **Capacités de réponse automatisée**

**Actions de réponse immédiate:**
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

### **Capacités médico-légales**

**Soutien à l'enquête:**
- **Conservation de la piste d'audit**: Journalisation immuable avec intégrité cryptographique
- **Collecte de preuves**: Collecte automatisée des artefacts de sécurité pertinents
- **Reconstruction de la chronologie**: Séquence détaillée des événements menant aux incidents de sécurité
- **Évaluation de l'impact**: Évaluation de l'étendue de la compromission et de l'exposition des données

## **Principes clés de l'architecture de sécurité**

### **Défense en profondeur**
- **Multiples couches de sécurité**: Aucun point de défaillance unique dans l'architecture de sécurité
- **Contrôles redondants**: Mesures de sécurité chevauchantes pour les fonctions critiques
- **Mécanismes de sécurité en cas d'échec**: Paramètres par défaut sécurisés lorsque les systèmes rencontrent des erreurs ou des attaques

### **Implémentation Zero Trust**
- **Ne jamais faire confiance, toujours vérifier**: Validation continue de toutes les entités et requêtes
- **Principe du moindre privilège**: Droits d'accès minimaux pour tous les composants
- **Micro-segmentation**: Contrôles réseau et d'accès granulaires

### **Évolution continue de la sécurité**
- **Adaptation au paysage des menaces**: Mises à jour régulières pour faire face aux menaces émergentes
- **Efficacité des contrôles de sécurité**: Évaluation et amélioration continues des contrôles
- **Conformité aux spécifications**: Alignement avec l'évolution des normes de sécurité MCP

---

## **Ressources de mise en œuvre**

### **Documentation officielle MCP**
- [Spécification MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Bonnes pratiques de sécurité MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Spécification d'autorisation MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Ressources de sécurité OWASP MCP**
- [Guide de sécurité OWASP MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 complet avec mise en œuvre sur Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Risques de sécurité officiels OWASP MCP
- [Atelier du sommet sur la sécurité MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Formation pratique en sécurité pour MCP sur Azure

### **Solutions de sécurité Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Normes de sécurité**
- [Bonnes pratiques de sécurité OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 pour les grands modèles de langage](https://genai.owasp.org/)
- [Cadre de cybersécurité NIST](https://www.nist.gov/cyberframework)

---

> **Important:** Ces contrôles de sécurité reflètent la Spécification MCP
> `2026-07-28`. Vérifiez toujours par rapport à la
> [documentation officielle actuelle](https://modelcontextprotocol.io/specification/2026-07-28/)
> car les normes continuent d'évoluer.

## À retenir

Choisissez des contrôles pour chaque frontière de confiance, puis vérifiez la mise en œuvre;
les listes de politiques d'exemple ne remplacent pas l'application.

## Prochaines étapes

- Précédent: [Bonnes pratiques de sécurité MCP](./mcp-security-best-practices.md)
- Retour à: [Leçon de sécurité](./README.md)
- Poursuivre le parcours principal: [Authentification simple](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->