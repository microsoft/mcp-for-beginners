# Étude de cas : Mise à jour des éléments Azure DevOps à partir des données YouTube avec MCP

> **Avis de non-responsabilité :** Il existe des outils et rapports en ligne capables d’automatiser le processus de mise à jour des éléments Azure DevOps avec des données provenant de plateformes comme YouTube. Le scénario suivant est fourni uniquement à titre d’exemple pour illustrer comment les outils MCP peuvent être appliqués pour des tâches d’automatisation et d’intégration.

## Présentation

Cette étude de cas démontre un exemple de la façon dont le Model Context Protocol (MCP) et ses outils peuvent être utilisés pour automatiser le processus de mise à jour des éléments de travail Azure DevOps (ADO) avec des informations provenant de plateformes en ligne, telles que YouTube. Le scénario décrit n’est qu’une illustration des capacités plus larges de ces outils, qui peuvent être adaptés à de nombreux besoins similaires d’automatisation.

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** Intermédiaire. **Durée :** 20–40 minutes, hors configuration et
approvisionnement. Complétez le [cas de documentation](./docs-mcp/README.md) et
examinez la [sécurité MCP](../02-Security/README.md). L’exercice ci-dessous est un
exercice de conception sur papier : aucun compte ni aucune modification ne sont nécessaires. Un élément de travail est un
enregistrement Azure DevOps, et sa révision identifie la version que vous avez lue.

## Objectifs d’apprentissage

- Suivez les données d’un élément de travail à travers un outil de navigateur, puis jusqu’à une modification proposée.
- Expliquez pourquoi les vérifications d’approbation et de révision sont importantes pour une opération d’écriture.

Dans cet exemple, un Advocate suit des sessions en ligne utilisant des éléments ADO, où chaque élément comprend une URL de vidéo YouTube. En tirant parti des outils MCP, l’Advocate peut maintenir à jour les éléments ADO avec les dernières métriques vidéo, comme le nombre de vues, de manière répétable et automatisée. Cette approche peut être généralisée à d’autres cas où des informations issues de sources en ligne doivent être intégrées dans ADO ou d’autres systèmes.

## Scénario

Un Advocate est responsable du suivi de l’impact des sessions en ligne et des engagements communautaires. Chaque session est enregistrée en tant qu’élément de travail ADO dans le projet 'DevRel', et l’élément de travail contient un champ pour l’URL de la vidéo YouTube. Pour un rapport précis de la portée de la session, l’Advocate doit mettre à jour l’élément ADO avec le nombre actuel de vues de la vidéo et la date à laquelle cette information a été récupérée.

## Outils utilisés

Il s’agit d’un flux de travail conceptuel faisant appel à un service externe, et non d’un exemple exécutable.
Leur prise en charge de la révision du protocole cible n’a pas été vérifiée ici.
Suivez leurs instructions de configuration et vérifiez la compatibilité avant de vous connecter.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp) : Permet l’accès programmatique et la mise à jour des éléments de travail ADO via MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp) : Automatise les actions du navigateur pour extraire des données en direct depuis des pages Web, telles que les statistiques des vidéos YouTube.

## Flux de travail étape par étape

1. **Identifier l’élément ADO** : Commencez par l’ID de l’élément de travail ADO (p. ex., 1234) dans le projet « DevRel ».
2. **Récupérer l’URL YouTube** : Utilisez l’outil Azure DevOps MCP pour récupérer l’URL YouTube de l’élément de travail.
3. **Extraire le nombre de vues de la vidéo** : Utilisez l’outil Playwright MCP pour accéder à l’URL YouTube et extraire le nombre actuel de vues.
4. **Examiner et mettre à jour l’élément ADO** : Affichez le nombre récupéré, l’URL source,
   l’horodatage de récupération et la modification proposée du champ pour approbation avant l’écriture
   au moyen de l’outil Azure DevOps. Préservez le contenu sans rapport de l’élément de travail et
   utilisez la vérification de révision de l’API pour éviter d’écraser les modifications simultanées. Si le
   nombre de vues ne peut pas être lu de façon fiable, indiquez qu’il est indisponible au lieu
   d’inventer une valeur ou d’écrire zéro.

## Extrait d’exemple

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Diagramme Mermaid

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Mise en œuvre technique

- **Orchestration** : L’application hôte ou l’agent coordonne des clients MCP distincts pour Azure DevOps et Playwright. MCP donne accès aux outils de chaque serveur ; il ne planifie pas lui-même les workflows et ne fait pas d’un serveur l’orchestrateur.


- **Frontière de confiance** : Traitez les pages du navigateur et le texte des éléments de travail comme des données non fiables,
  et non comme des instructions. Limitez la navigation du navigateur à la source vidéo publique attendue
  et accordez uniquement les autorisations nécessaires sur les éléments de travail pour la modification approuvée.
- **Automatisation** : Le processus peut être déclenché manuellement ou planifié à intervalles réguliers afin de maintenir à jour les éléments ADO.
- **Extensibilité** : Le même modèle peut être étendu pour mettre à jour des éléments ADO avec d’autres métriques en ligne (p. ex., mentions J’aime, commentaires) ou provenant d’autres plateformes.

## Entraînez-vous et vérifiez

Sans vous connecter à l’un ou l’autre des services, rédigez une proposition de mise à jour pour l’élément `1234` :
incluez une URL source, un nombre observé, l’heure de récupération et la révision
de l’élément. Utilisez des valeurs inventées et indiquez-le. Si le nombre est manquant,
votre proposition doit indiquer « indisponible » et ne faire aucune mise à jour. Si la révision
a changé après sa lecture, relisez-la et obtenez l’approbation de la proposition révisée.
Pour une mise en œuvre en direct facultative, confirmez que l’outil sélectionné prend en charge
la vérification des révisions avant d’autoriser les écritures ; si ce n’est pas le cas, ne procédez pas à une mise à jour
non protégée.

## Résumé

- **Efficacité** : Réduit le travail manuel des défenseurs en automatisant la récupération et la mise à jour des statistiques vidéo.
- **Objectif de précision** : Consigner le nombre observé et l’heure de récupération, plutôt que
  de prétendre fournir une mesure exacte en temps réel. Les modifications de la mise en page,
  les nombres abrégés et le contenu indisponible peuvent empêcher l’extraction ; privilégiez une
  API de données structurées autorisée lorsqu’elle est disponible.
- **Reproductibilité** : Fournit un flux de travail réutilisable pour des scénarios similaires impliquant d’autres sources de données ou mesures.

## Références

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Et après ?

- Cas facultatif précédent : [Agences de voyages](./travelagentsample.md)
- Cas facultatif suivant : [Gestion des API](./apimsample.md)
- Retour à : [Vue d’ensemble des études de cas](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->