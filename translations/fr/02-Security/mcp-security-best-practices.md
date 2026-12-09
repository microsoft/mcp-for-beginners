# Bonnes pratiques de sécurité MCP

Cette leçon cible la [Spécification MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau :** Référence intermédiaire à avancée. **Temps estimé :** 30 minutes,
hors configuration.

**Prérequis :** Complétez d'abord la [leçon sur la sécurité](./README.md). Un
**JWT** est un format de jeton qui contient des revendications ; son audience désigne le service visé et
sa portée (scope) indique les opérations autorisées. Les
[termes avancés](./README.md#terms-for-the-advanced-references) expliquent MRTR,
PKCE et l'enregistrement des clients.

## Objectifs d'apprentissage

Après avoir lu cette référence, vous serez capable de :

- Distinguer la validation des jetons, la propriété des états et les contrôles du contenu des outils.
- Choisir quelles sections de la liste de contrôle de sécurité s'appliquent à un examen de serveur.

## Choisir une voie d'examen

Commencez par la sécurité des jetons, les poignées d'état, les menaces spécifiques à l'IA et les permissions
(sections 1–4). Les sections 5–12 couvrent les pratiques opérationnelles et d'entreprise optionnelles
Pratiques. Pour chaque contrôle, identifiez le composant qui l'applique et les
preuves que vous examineriez ; une liste de contrôle seule ne sécurise pas un serveur.

**Vérifier :** Si un appelant présente un jeton valide pour un autre serveur, ce serveur doit-il
ce serveur doit l'accepter ? Non. Un jeton doit être émis pour ce serveur et satisfaire ses
exigences d'autorisation, y compris toute portée (scope) requise.

> **Important :** Ce document reflète
> [Spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> et les
> [Bonnes pratiques de sécurité MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Suivez la [spécification d'autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
et la [liste de contrôle actuelle du modèle de requête](./README.md#secure-the-current-request-model).
Utilisez l'[exemple d'autorisation exécutable](./samples/cimd-dcr-auth/README.md) pour
pratiquer la validation JWT par requête et les portées spécifiques à chaque opération.

## Limites actuelles du protocole

MCP `2026-07-28` est sans état : pas de `initialize`, d'en-têtes de session de protocole, ni de
flux GET autonome. Découvrez les capacités avec `server/discover` et envoyez
les champs réservés `_meta` avec chaque requête. Sur HTTP, reflétez la version,
la méthode et l'opération nommée dans `MCP-Protocol-Version`, `Mcp-Method`, et
`Mcp-Name`. Validez `Host` et la présence de `Origin`.

Les résultats comportent `resultType` ; gardez privées les indications de cache dépendant de l'appelant et
réautorisez les lectures mises en cache. Les entrées supplémentaires utilisent MRTR, pas des
requêtes initiées par le serveur. Lieez les `requestState` protégés par intégrité à l'appelant,
à l'opération originale et à la date d'expiration ; réautorisez les nouvelles tentatives et appliquez
l'utilisation unique si nécessaire.

## 🏔️ Formation pratique en sécurité

Pour une expérience pratique d'implémentation, nous recommandons l'**[Atelier MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - une expédition guidée complète pour sécuriser les serveurs MCP sur Azure. L'atelier couvre tous les risques OWASP MCP Top 10 selon une méthodologie « vulnérable → exploitation → correction → validation ».

Toutes les pratiques de ce document sont alignées avec le **[Guide de sécurité OWASP MCP pour Azure](https://microsoft.github.io/mcp-azure-security-guide/)** pour des conseils d'implémentation spécifiques à Azure.

## Pratiques de sécurité essentielles pour les implémentations MCP

Le Model Context Protocol introduit des défis de sécurité uniques qui s'étendent
au-delà de la sécurité logicielle traditionnelle. Ces pratiques traitent des exigences fondamentales
et des menaces spécifiques au MCP, y compris l'injection de prompt, l'empoisonnement d'outils,
le détournement de poignées d'état, les problèmes de confused deputy, et les
vulnérabilités de passage (passthrough) de jetons.

### **Exigences de sécurité OBLIGATOIRES** 

**Critical Requirements from MCP Specification:**

> **MUST NOT** : Les serveurs MCP **MUST NOT** n'acceptent aucun jeton qui n'a pas été explicitement émis pour le serveur MCP
> 
> **MUST** : Les serveurs MCP implémentant l'autorisation **MUST** vérifier TOUTES les requêtes entrantes
>  
> **MUST NOT** : Les serveurs MCP **MUST NOT** ne doivent pas traiter la possession d'une poignée d'état comme une authentification
>
> **MUST** : Les serveurs proxy MCP utilisant un ID client tiers statique **MUST**
> obtenir le consentement pour chaque client MCP avant de transférer l'autorisation

---

## 1. **Sécurité des jetons et authentification**

**Contrôles d'authentification et d'autorisation :**
   - **Revue d'autorisation rigoureuse** : Effectuez des audits complets de la logique d'autorisation du serveur MCP pour garantir que seuls les utilisateurs et clients prévus peuvent accéder aux ressources
   - **Intégration d'un fournisseur d'identité externe** : Utilisez des fournisseurs d'identité établis comme Microsoft Entra ID plutôt que d'implémenter une authentification personnalisée
   - **Validation de l'audience du jeton** : Validez toujours que les jetons ont été explicitement émis pour votre serveur MCP - n'acceptez jamais de jetons en provenance d'amont
   - **Cycle de vie approprié des jetons** : Mettez en œuvre une rotation sécurisée des jetons, des politiques d'expiration et prévenez les attaques par rejeu de jetons
   - **Découverte des ressources** : Publiez les métadonnées RFC 9728 et un `resource_metadata`
     challenge ; incluez RFC 8707 `resource` dans les requêtes d'autorisation et de jeton
   - **Association d'émetteur** : Stockez les enregistrements et les jetons indexés par émetteur et
     réenregistrez-vous auprès d'un serveur d'autorisation nouvellement sélectionné

**Stockage protégé des jetons :**
   - Utilisez Azure Key Vault ou des magasins d'identifiants sécurisés similaires pour tous les secrets
   - Mettez en place le chiffrement des jetons au repos et en transit
   - Rotation régulière des identifiants et surveillance des accès non autorisés

## 2. **Sécurité des poignées d'état et du transport**

**Pratiques de gestion sécurisée de l'état applicatif :**

- **Poignées d'état opaques** : Utilisez des poignées sécurisées et non déterministes pour
   l'état applicatif qui s'étend sur plusieurs requêtes
- **Liaison spécifique à l'utilisateur** : Associez les poignées côté serveur au principal authentifié
   et refusez la réutilisation entre utilisateurs
- **Gestion du cycle de vie** : Faites expirer et révoquez les poignées pour limiter les
   fenêtres de vulnérabilité
- **Autorisation par requête** : Ne traitez jamais une poignée d'état comme une authentification ;
   autorisez chaque requête qui en présente une

**Sécurité de la couche de transport :**

- Exigez HTTPS pour les transports HTTP distants en production
- Utilisez l'isolation des processus et des identifiants d'environnement pour les serveurs stdio locaux
- Configurez TLS moderne avec une rotation et une validation appropriées des certificats

## 3. **Protection contre les menaces spécifiques à l'IA** 🤖

**Défense contre l'injection de prompt :**
   - **Microsoft Prompt Shields** : Déployez les AI Prompt Shields pour la détection avancée et le filtrage des instructions malveillantes
   - **Validation des entrées** : Validez les arguments et appliquez l'autorisation ; la validation des entrées seule n'empêche pas toutes les injections de prompt ni toutes les attaques de type confused deputy
   - **Limites de contenu** : Traitez la sortie des outils, le texte des ressources et les métadonnées comme
     des données non fiables. Les délimiteurs et les classificateurs ne sont pas des contrôles d'autorisation

**Prévention de l'empoisonnement d'outils :**
   - **Validation des métadonnées d'outil** : Mettez en œuvre des contrôles d'intégrité pour les définitions d'outil et surveillez les changements inattendus
   - **Surveillance dynamique des outils** : Surveillez le comportement à l'exécution et configurez des alertes pour les motifs d'exécution inattendus
   - **Flux d'approbation** : Exigez une approbation explicite de l'utilisateur pour les modifications d'outil et les changements de fonctionnalités

## 4. **Contrôle d'accès et permissions**

**Principe du moindre privilège :**
   - Accordez aux serveurs MCP uniquement les permissions minimales requises pour la fonctionnalité prévue
   - Mettez en œuvre un contrôle d'accès basé sur les rôles (RBAC) avec des permissions granulaires
   - Revues régulières des permissions et surveillance continue pour détecter les escalades de privilèges

**Contrôles de permissions à l'exécution :**
   - Appliquez des limites de ressources pour prévenir les attaques d'épuisement des ressources
   - Utilisez l'isolation par conteneur pour les environnements d'exécution des outils  
   - Restreignez l'accès au système de fichiers après canonicalisation et résolution des liens symboliques ;
     des arguments de chemin explicites et des URI de ressources n'accordent pas la permission
   - Mettez en œuvre l'accès juste-à-temps pour les fonctions administratives

## 5. **Sécurité du contenu et surveillance**

**Mise en œuvre de la sécurité du contenu :**
   - **Intégration Azure Content Safety** : Utilisez Azure Content Safety pour détecter les contenus nuisibles, les tentatives de jailbreak et les violations de politique
   - **Analyse comportementale** : Mettez en œuvre une surveillance comportementale à l'exécution pour détecter les anomalies dans l'exécution du serveur MCP et des outils
   - **Journalisation exhaustive** : Enregistrez toutes les tentatives d'authentification, les invocations d'outils et les événements de sécurité avec un stockage sécurisé et infalsifiable

**Surveillance continue :**
   - Alertes en temps réel pour les motifs suspects et les tentatives d'accès non autorisées  
   - Intégration avec des systèmes SIEM pour la gestion centralisée des événements de sécurité
   - Audits de sécurité réguliers et tests d'intrusion des implémentations MCP

## 6. **Sécurité de la chaîne d'approvisionnement**

**Vérification des composants :**
   - **Analyse des dépendances** : Utilisez un scanner automatisé de vulnérabilités pour toutes les dépendances logicielles et les composants IA
   - **Validation de provenance** : Vérifiez l'origine, la licence et l'intégrité des modèles, des sources de données et des services externes
   - **Paquets signés** : Utilisez des paquets signés cryptographiquement et vérifiez les signatures avant le déploiement

**Pipeline de développement sécurisé :**
   - **GitHub Advanced Security** : Mettez en œuvre le scan de secrets, l'analyse des dépendances et l'analyse statique CodeQL
   - **Sécurité CI/CD** : Intégrez la validation de sécurité tout au long des pipelines de déploiement automatisés
   - **Intégrité des artefacts** : Mettez en œuvre une vérification cryptographique pour les artefacts et configurations déployés

## 7. **Sécurité OAuth et prévention du confused deputy**

**Implémentation OAuth 2.1 :**

- **PKCE** : Utilisez le flux d'autorisation par code avec **S256**
- **Enregistrement du client** : Privilégiez les documents de métadonnées d'ID client ou
  la pré-enregistrement ; n'utilisez l'enregistrement dynamique de client obsolète qu'en tant que
  solution de repli de compatibilité
- **Consentement explicite** : Les proxys MCP utilisant un ID client tiers statique doivent
  obtenir le consentement pour chaque client MCP avant de transférer l'autorisation
- **Validation du Redirect URI** : Exigez une vérification exacte du redirect URI et de l'ID client
- **Émetteur de la réponse** : Comparez un present RFC 9207 `iss` exactement avec le
  l'émetteur validé enregistré avant de rediriger, même s'il n'a pas été annoncé.
  Rejetez un `iss` manquant lorsque le support a été annoncé, avant l'échange de code
- **CIMD et discovery SSRF** : Validez l'identité des métadonnées et les redirect URIs.
  Restreignez la sortie, les IP résolues, les redirections, les changements DNS, les tailles de réponse, et
  les délais d'attente ; n'assumez pas qu'une URL HTTPS est sûre à récupérer

### Notes héritées

[Roots, Sampling, Logging et DCR sont obsolètes](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
non supprimés de cette révision. Privilégiez les arguments de chemin explicites avec un jail,
les API directes du fournisseur, stderr/OpenTelemetry, et CIMD ou le pré-enregistrement.
Si la journalisation du protocole est conservée, définissez `io.modelcontextprotocol/logLevel` dans
l'`_meta` de chaque requête ; n'utilisez pas un réglage de niveau de journalisation persistant.

**Sécurité des proxys :**

- Empêchez les contournements d'autorisation via l'exploitation d'un ID client statique
- Mettez en place des flux d'approbation appropriés pour l'accès aux API tierces
- Surveillez le vol de codes d'autorisation et les accès API non autorisés

## 8. **Réponse aux incidents et récupération**

**Capacités de réponse rapide :**
   - **Réponse automatisée** : Mettez en place des systèmes automatisés pour la rotation des identifiants et le confinement des menaces
   - **Procédures de retour en arrière** : Capacité de revenir rapidement à des configurations et composants connus sains
   - **Capacités médico-légales** : Pistes d'audit détaillées et journalisation pour l'investigation des incidents

**Communication et coordination :**
   - Procédures d'escalade claires pour les incidents de sécurité
   - Intégration avec les équipes de réponse aux incidents de l'organisation
   - Simulations régulières d'incidents de sécurité et exercices sur table (tabletop)

## 9. **Conformité et gouvernance**

**Conformité réglementaire :**
   - Assurez-vous que les implémentations MCP respectent les exigences spécifiques à l'industrie (GDPR, HIPAA, SOC 2)
   - Mettez en place une classification des données et des contrôles de confidentialité pour le traitement des données IA
   - Maintenez une documentation complète pour les audits de conformité

**Gestion du changement :**
   - Processus formels de revue de sécurité pour toutes les modifications du système MCP
   - Contrôle de version et flux d'approbation pour les changements de configuration
   - Evaluations régulières de conformité et analyse des écarts

## 10. **Contrôles de sécurité avancés**

**Architecture Zero Trust :**
   - **Ne jamais faire confiance, toujours vérifier** : Vérification continue des utilisateurs, appareils et connexions
   - **Micro-segmentation** : Contrôles réseau granulaires isolant les composants MCP individuels
   - **Accès conditionnel** : Contrôles d'accès basés sur le risque s'adaptant au contexte et au comportement actuels

**Protection des applications à l'exécution :**
   - **Runtime Application Self-Protection (RASP)** : Déployez des techniques RASP pour la détection des menaces en temps réel
   - **Surveillance des performances applicatives** : Surveillez les anomalies de performance pouvant indiquer des attaques
   - **Politiques de sécurité dynamiques** : Mettez en œuvre des politiques de sécurité qui s'adaptent en fonction du paysage de menaces actuel

## 11. **Intégration dans l'écosystème de sécurité Microsoft**

**Sécurité Microsoft complète :**
   - **Microsoft Defender for Cloud** : Gestion de la posture de sécurité cloud pour les charges de travail MCP
   - **Azure Sentinel** : Capacités SIEM et SOAR natives cloud pour une détection avancée des menaces
   - **Microsoft Purview** : Gouvernance des données et conformité pour les workflows IA et les sources de données

**Gestion des identités et des accès :**
   - **Microsoft Entra ID** : Gestion des identités d'entreprise avec des politiques d'accès conditionnel
   - **Privileged Identity Management (PIM)** : Accès juste-à-temps et flux d'approbation pour les fonctions administratives
   - **Identity Protection** : Accès conditionnel basé sur le risque et réponse automatisée aux menaces

## 12. **Évolution continue de la sécurité**

**Se tenir à jour :**
   - **Surveillance des spécifications** : Revue régulière des mises à jour de la spécification MCP et des changements de recommandations de sécurité
   - **Renseignement sur les menaces** : Intégration des flux de menaces spécifiques à l'IA et des indicateurs de compromission
   - **Engagement avec la communauté de sécurité** : Participation active à la communauté de sécurité MCP et aux programmes de divulgation de vulnérabilités

**Sécurité adaptative :**
   - **Sécurité du Machine Learning** : Utilisez la détection d'anomalies basée sur le ML pour identifier de nouveaux schémas d'attaque
   - **Analytique de sécurité prédictive** : Mettez en œuvre des modèles prédictifs pour l'identification proactive des menaces
   - **Automatisation de la sécurité** : Mises à jour automatisées des politiques de sécurité basées sur le renseignement sur les menaces et les changements de spécification

---

## **Ressources de sécurité critiques**

### **Documentation officielle MCP**
- [Spécification MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Bonnes pratiques de sécurité MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Spécification d'autorisation MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Ressources de sécurité OWASP MCP**
- [Guide de sécurité OWASP MCP pour Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Top 10 OWASP MCP complet avec implémentation sur Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Risques de sécurité officiels OWASP MCP
- [Atelier Sommet sécurité MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Formation pratique en sécurité pour MCP sur Azure

### **Solutions de sécurité Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID Security](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Normes de sécurité**
- [Meilleures pratiques de sécurité OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [Top 10 OWASP pour les grands modèles de langage](https://genai.owasp.org/)
- [Cadre de gestion des risques pour l'IA du NIST](https://www.nist.gov/itl/ai-risk-management-framework)

### **Guides de mise en œuvre**
- [Passerelle d'authentification MCP pour Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID avec serveurs MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Avis de sécurité:** Les pratiques de sécurité MCP évoluent rapidement. Vérifiez toujours
> par rapport à la [spécification MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
> et à la [documentation de sécurité officielle](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> avant la mise en œuvre.

## À retenir

La validation des jetons, les décisions d'accès, les vérifications de propriété d'état et l'inspection du contenu
protègent des frontières différentes. Aucun ne remplace les autres.

## Prochaines étapes

- Précédent : [Référence rapide de sécurité](./mcp-best-practices.md)
- Suivant optionnel : [Contrôles de sécurité MCP](./mcp-security-controls.md)
- Retour à : [Aperçu du module Sécurité](./README.md)
- Poursuivre le parcours principal : [Authentification simple](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->