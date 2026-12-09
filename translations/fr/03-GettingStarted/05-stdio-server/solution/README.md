# Solutions de serveurs stdio MCP

Cette leçon porte sur la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Après la [leçon sur stdio](../README.md), choisissez une solution. Chaque guide explique
ses prérequis d'exécution et comment la lancer. Stdio (entrée et sortie standard)
connecte un client à un processus local. Utilisez Streamable HTTP pour un serveur
hébergé séparément ; l'ancien HTTP+SSE est obsolète.

Choisissez un environnement d'exécution :

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Les solutions présentent des outils via stdio. Stdio évite d'écouter sur un port HTTP local,
mais ne remplace ni une implémentation sûre des outils ni l'autorisation. Suivez les
instructions de chaque guide pour un client compatible avec le protocole cible.

## Et ensuite

Continuez avec [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->