# Implémentation de la sécurité du contenu Azure avec MCP

Cette leçon cible la [spécification MCP du 2026-07-28][mcp-spec].
Appliquez les [exigences d’autorisation actuelles](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
et les [meilleures pratiques officielles en matière de sécurité](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Elle décrit un modèle d’intégration, et non une implémentation exécutable du SDK Azure.
Aucune ressource Azure n’est déployée par l’exemple local d’autorisation fourni.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau :** Référence de conception intermédiaire. **Temps estimé :** 20 minutes,
hors configuration.

**Prérequis :** Lisez les [concepts de sécurité du contenu Azure](./azure-content-safety.md)
et suivez la [leçon de sécurité](./README.md). Le **middleware** est du code qui
s’exécute dans le cadre du traitement des requêtes ; un **classificateur** analyse le contenu pour détecter
les risques potentiels. Le résultat d’un classificateur n’accorde pas d’autorisation. Consultez les
[termes avancés](./README.md#terms-for-the-advanced-references) pour connaître les termes relatifs aux requêtes OAuth.
Cette page décrit où placer les vérifications ; il ne s’agit pas d’une implémentation exécutable du
SDK Azure. Utilisez le guide de démarrage rapide Azure lié pour configurer le service.

## Objectifs d’apprentissage

Après avoir lu cette référence de conception, vous serez en mesure de :

- Placer l’inspection du contenu et l’autorisation dans un flux de requête.
- Décrire la marche à suivre lorsqu’un contrôle d’inspection obligatoire expire.

> **Risque OWASP MCP traité** : [MCP06 - Subversion du flux d’intention](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Pour renforcer la sécurité MCP contre les injections d’invite, l'empoisonnement d’outil et autres vulnérabilités spécifiques à l’IA, l’intégration d’Azure Content Safety est fortement recommandée. Ce guide d’implémentation est aligné avec le [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3 : Sécurité E/S.

## Intégration avec le serveur MCP

Pour intégrer Azure Content Safety avec votre serveur MCP, ajoutez le filtre de sécurité du contenu en tant que middleware dans votre pipeline de traitement des requêtes :

1. Initialisez le filtre au démarrage du serveur.
2. Authentifiez chaque requête, validez les portées et les arguments, et vérifiez ses
   `Host`, `Origin`, `_meta` réservés et les en-têtes HTTP répliqués.
3. Examinez le contenu non fiable avant l'exécution de l'outil. Gardez les autorisations
   d'opération indépendantes de la décision du classificateur de contenu.
4. Examinez le contenu sortant avant de le renvoyer, y compris le contenu obtenu
   auprès des outils en aval. Préservez l'enveloppe `resultType` du protocole.
5. Consignez les événements de sécurité expurgés et déclenchez une alerte en cas de violation des politiques sans
   enregistrer de jetons, de données personnelles ou de contenu sensible brut.
6. En cas d'échec de l'inspection, interrompez l'action protégée et renvoyez une
   erreur explicite. Ne continuez jamais comme si une vérification de sécurité avait réussi.

MCP `2026-07-28` ne comporte ni poignée de main d’initialisation ni session de protocole. Utilisez
`server/discover` et des arguments explicites ou des handles liés au principal. Pour
MRTR, réautorisez et inspectez le contenu à chaque nouvelle tentative ; vérifiez le
`requestState` protégé avant de l’utiliser. Consultez la
[liste de contrôle du modèle de requête](./README.md#secure-the-current-request-model).

L’inspection du contenu peut aider à identifier du texte dangereux ou malveillant, mais elle ne peut pas
garantir la détection de l’empoisonnement des outils, de l’exfiltration de données ou de contenu nuisible.
Utilisez les contrôles d’intégrité des outils, les contrôles d’accès et le traitement des sorties comme défenses
distinctes.

## Vérifier un chemin d’échec

Supposons que le délai d'attente du service d'inspection soit dépassé avant qu'un outil n'effectue une action
que votre politique exige qu'il inspecte. Arrêtez cette action et renvoyez une
erreur explicite au lieu de considérer le délai d'attente comme un résultat positif. Ne réessayez que
lorsqu'une nouvelle demande est autorisée et que l'inspection réussit.

## Bonnes pratiques pour l’intégration d’Azure Content Safety

1. **Listes de blocage personnalisées** : créez des listes de blocage personnalisées spécifiquement pour les motifs d'injection MCP
2. **Ajustement de la sévérité** : ajustez les seuils de sévérité en fonction de votre cas d'utilisation spécifique et de votre tolérance au risque
3. **Couverture complète** : appliquez les vérifications de sécurité du contenu à toutes les entrées et sorties
4. **Mise en cache** : indexez les résultats d'inspection par contenu, version de la politique/du modèle et
   limite du tenant. Respectez `ttlMs`/`cacheScope` pour les résultats MCP ; ne réutilisez pas
   le contenu mis en cache ni les décisions d'autorisation d'un autre principal.
5. **Comportement en cas d'échec** : refusez par défaut les opérations nécessitant une inspection
   lorsque le service expire ou est indisponible ; renvoyez une erreur explicite
6. **Commentaires des utilisateurs** : fournissez des commentaires clairs aux utilisateurs lorsque du contenu est bloqué pour des raisons de sécurité
7. **Amélioration continue** : mettez régulièrement à jour les listes de blocage et les motifs en fonction des nouvelles menaces

Les classificateurs n'empêchent pas toujours les injections de prompt. Traitez le
contenu accepté comme non fiable, appliquez le principe du moindre privilège, verrouillez l'accès au système de fichiers après
avoir résolu les liens symboliques et exigez une approbation humaine pour les actions sensibles.

## Ressources supplémentaires

### Guide de sécurité OWASP MCP
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 complet avec implémentation Azure  
- [MCP06 - Injection d’invite](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Schémas détaillés de mitigation d’injection d’invite  
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) - Camp pratique 3 : Sécurité E/S couvre la sécurité du contenu  

### Documentation Azure
- [Présentation d’Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)  
- [Documentation Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)  
- [Démarrage rapide Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)  

## À retenir

Inspecter le contenu comme une couche distincte et interrompre les actions protégées lorsqu'une inspection requise
échoue. Continuer à autoriser les demandes et à restreindre l'accès aux outils.

## Et ensuite

- Précédent : [Concepts de sécurité du contenu Azure](./azure-content-safety.md)
- Retour à : [Leçon sur la sécurité](./README.md)
- Poursuivez le parcours principal : [Authentification simple](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->