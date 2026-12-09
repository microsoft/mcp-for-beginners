# Sécurité MCP Avancée avec Azure Content Safety

Cette leçon cible [la spécification MCP du 2026-07-28][mcp-spec].
Appliquez les [exigences actuelles en matière d’autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
et les [bonnes pratiques de sécurité](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
avant d’ajouter l’inspection du contenu. Le filtrage du contenu constitue une couche de défense,
et non une preuve qu’une opération est autorisée ou que la sortie d’un outil est sûre.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau :** Concept de niveau débutant à intermédiaire. **Durée estimée :** 20 minutes,
sans compter la configuration.

**Prérequis :** Suivez d’abord la [leçon sur la sécurité](./README.md). Une
**tentative de jailbreak** cherche à amener un système d’IA à ignorer ses mesures de protection.
L’inspection du contenu vérifie si le texte présente des risques ; elle ne détermine pas si un appelant
est autorisé. Ce concept ne nécessite ni compte Azure ni déploiement.

## Objectifs d’apprentissage

Après avoir lu ce concept, vous serez en mesure de :

- Décrire comment l’inspection du contenu peut aider à repérer les textes à risque.
- Expliquer pourquoi un résultat d’inspection positif ne remplace pas l’autorisation.

Pour JWT et MRTR, consultez les [termes avancés](./README.md#terms-for-the-advanced-references).

> **Risque MCP OWASP adressé** : [MCP06 - Subversion du flux d’intention](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety fournit plusieurs outils puissants qui peuvent renforcer la sécurité de vos implémentations MCP. Pour une expérience pratique d’implémentation, consultez [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3 : Sécurité E/S.

## Shields de Prompt

Les protections Prompt Shields de l’IA de Microsoft aident à détecter les tentatives d’injection de prompt directe et indirecte
via :

1. **Détection avancée** : Utilise le machine learning pour identifier les instructions malveillantes intégrées dans le contenu.
2. **Mise en lumière** : Transforme le texte d’entrée pour aider les systèmes d’IA à distinguer entre instructions valides et entrées externes.
3. **Délimiteurs et marquage des données** : Marque les limites entre les données de confiance et non fiables.
4. **Intégration Content Safety** : Fonctionne avec Azure AI Content Safety pour détecter les tentatives de jailbreak et les contenus nuisibles.
5. **Mises à jour continues** : Microsoft met régulièrement à jour les mécanismes de protection contre les menaces émergentes.

## Implémentation d’Azure Content Safety avec MCP

Une application peut combiner plusieurs contrôles :
- Analyse des entrées avant traitement
- Validation des sorties avant retour
- Utilisation de listes de blocage pour les schémas nuisibles connus
- Exploitation des modèles de sécurité de contenu continuellement mis à jour d’Azure

## Préserver les limites des requêtes et de confiance

Autorisez chaque requête indépendamment. Validez les champs `_meta` requis
et les en-têtes HTTP `MCP-Protocol-Version`, `Mcp-Method` et `Mcp-Name` applicables
avant l’envoi. Il n’y a pas de handshake MCP ni de session de protocole.
Utilisez `server/discover`, des arguments d’outil explicites et des handles d’état
liés au principal, comme décrit dans la [liste de contrôle du module](./README.md#secure-the-current-request-model).

Traitez les documents récupérés et les résultats des outils comme des données non fiables, même après qu’un
classifieur les a acceptés. Restreignez les permissions des outils, confinez l’accès au système de fichiers,
et exigez une approbation pour les actions sensibles. Un détecteur peut ne pas repérer une injection ;
il ne doit jamais accorder de nouvelles permissions ni remplacer la validation JWT/des portées.
Les nouvelles tentatives MRTR nécessitent une nouvelle autorisation et des vérifications du contenu.

## Vérifiez votre compréhension

Un appelant autorisé demande un résumé d’un document récupéré. Un
service d’inspection du contenu ne signale pas le document, mais celui-ci contient une instruction
d’envoyer d’autres fichiers ailleurs. L’assistant doit-il les envoyer ?

**Réponse :** Non. Un détecteur peut ne pas repérer une attaque, et un résultat positif
n'accorde pas l'autorisation d'envoyer des fichiers. Considérez le document comme non fiable et
autorisez séparément l'action proposée et, le cas échéant, demandez une approbation.

## Ressources Azure Content Safety

Pour en savoir plus sur l’implémentation d’Azure Content Safety avec vos serveurs MCP, consultez ces ressources officielles :

1. [Documentation sur Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Documentation officielle sur Azure Content Safety.
2. [Documentation de Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Découvrez comment prévenir les attaques par injection de prompt.
3. [Référence de l’API Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Référence détaillée de l’API pour implémenter Content Safety.
4. [Guide de démarrage rapide : Azure Content Safety avec C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Guide d’implémentation rapide utilisant C#.
5. [Bibliothèques clientes de Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Bibliothèques clientes pour différents langages de programmation.
6. [Détection des tentatives de jailbreak](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Conseils spécifiques pour détecter et prévenir les tentatives de jailbreak.
7. [Bonnes pratiques de sécurité d’Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Conseils de défense en profondeur, notamment sur le filtrage du contenu et Prompt Shields.

Pour une implémentation plus approfondie, consultez notre [guide d’implémentation Azure Content Safety](./azure-content-safety-implementation.md).

## À retenir

L’inspection du contenu aide à repérer les textes à risque, mais ne transforme pas un contenu non fiable
en instruction autorisée.

## Et ensuite

- Précédent : [Leçon de sécurité](./README.md)
- Suivant facultatif : [Modèle d’implémentation d’Azure Content Safety](./azure-content-safety-implementation.md)
- Revenir à : [Vue d’ensemble du module de sécurité](./README.md)
- Poursuivez le parcours principal : [Authentification simple](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->