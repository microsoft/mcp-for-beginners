# Où a été déplacée la leçon 3.14 : demander à un utilisateur ou à un modèle

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Les exemples autonomes de résumés de billets de blogue et de descriptions de produits ont été
supprimés. L’échantillonnage est obsolète en vertu de SEP-2577, même lorsque sa charge utile transite
par une requête à plusieurs allers-retours (MRTR). Les nouvelles implémentations devraient utiliser
des API directes des fournisseurs de modèles. Consultez le [registre des fonctionnalités obsolètes](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
et le [journal des révisions](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Ce qui l’a remplacée

Choisissez la ligne qui correspond à ce que vous cherchez à faire :

| Vous voulez… | Allez à | Pourquoi |
| --- | --- | --- |
| **Demander à un utilisateur** une valeur manquante et non sensible | [3.18 requêtes à plusieurs allers-retours](../18-multi-round-trip/README.md) | Le serveur renvoie un résultat `input_required` contenant une requête de sollicitation, et le client réessaie avec la réponse de l’utilisateur. Les exemples Python, TypeScript et C# sont exécutables. |
| **Demander à un modèle** de générer du texte à partir de votre serveur | [5.6 Appeler un modèle directement](../../05-AdvancedTopics/mcp-sampling/README.md) | Le serveur gère la configuration du fournisseur, les limites de coût et les identifiants. Cela remplace également la comparaison directe avec les LLM supprimée. |
| **Demander à un modèle** depuis votre client ou votre hôte | [3.3 Clients LLM](../03-llm-client/README.md) | Le client conserve les identifiants du fournisseur, le choix du modèle et l’approbation des outils. Les exemples couvrent Python, TypeScript, C#, Java et Rust. |
| **Fournir du contexte au serveur**, par exemple le document à utiliser | [3.17 Cœur sans état](../17-stateless-core/README.md) et [5.4 Contexte explicite](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Utilisez des arguments autorisés, des URI de ressources et des handles liés à l’appelant plutôt qu’une capacité Roots. |

Gardez l’état de continuation opaque et renvoyez-le sans le modifier. L’intégrité et
l’expiration de l’état ne remplacent pas l’autorisation de l’appelant et n’empêchent pas les écritures en double :
autorisez chaque nouvelle tentative et utilisez une clé d’idempotence durable liée à l’appelant pour les mutations.
Les [vérifications Python partagées](../tests/python/README.md#protocol-and-security-checks)
conservent la couverture des cas d’altération, d’expiration, de liaison requête/appelant et de rejeu, avec une
fixture de test réservée à la sollicitation.

Cette page reste disponible à titre de note de remplacement pour les signets existants. Aucune consigne sur l’échantillonnage
ni aucun exemple exécutable d’échantillonnage ne s’y trouve.

## Et ensuite

Continuez avec [MCP Apps](../15-mcp-apps/README.md) ou retournez au
[parcours d’apprentissage](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->