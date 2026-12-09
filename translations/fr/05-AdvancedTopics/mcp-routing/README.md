# Acheminer les requêtes d’outils MCP

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilisez Python **3.13.17** et `mcp` **2.3.0** du module
[exigences](../../../../05-AdvancedTopics/requirements.txt).

**Étape 5 · Avancé · Durée estimée : 60 à 120 minutes**, hors configuration, téléchargements
et provisionnement cloud. Terminez le [module 09](../../09-CaseStudy/README.md)
et préparez [l’environnement de test local](../README.md#run-and-validate).
Le routage choisit la destination qui traite une requête.
Le contrôle de flux ralentit ou rejette les nouveaux travaux lorsqu’un service atteint sa capacité.
Une opération idempotente peut être répétée sans provoquer d’effet supplémentaire.

## Objectifs d’apprentissage

- Implémenter le routage basé sur le contenu vers des services connus.
- Distinguer le routage applicatif du routage par méthode/nom HTTP.
- Planifier l’équilibrage de charge avec des délais d’expiration, des contrôles d’intégrité et du contrôle de flux.
- Appliquer l’autorisation avant de sélectionner un serveur principal.

## Exécuter l’exemple

Le [serveur avancé](../../../../05-AdvancedTopics/samples/advanced_server.py) expose l’outil
`route_query` via le SDK MCP officiel. Son énumération de sujets sélectionne
l’un des deux serveurs principaux connus, `weather` ou `security`, et renvoie à la fois le texte et
un identifiant de source. Les destinations non prises en charge échouent à la validation du schéma.

Depuis `05-AdvancedTopics` :

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Le client affiche la découverte du protocole et les documents de test ; il n’appelle pas
`route_query`. Le test appelle cet outil avec `security` et vérifie que
le `source` du résultat est `security` ; il vérifie également qu’une URL arbitraire est
rejetée. Le résumé de réussite/échec de pytest est affiché. Si `mcp` ne peut pas être importé,
activez l’environnement dans la [configuration du module](../README.md#run-and-validate).

Le [pont Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
montre un modèle qui sélectionne cet outil, avec une liste d’autorisation explicite et une approbation
avant que l’hôte n’effectue l’appel. Le modèle ne peut pas fournir une URL de destination
arbitraire ni modifier les outils autorisés.

## Couches de routage

| Couche | Responsabilité |
| --- | --- |
| Transport HTTP MCP | Associer `Mcp-Method`/`Mcp-Name` à l’opération |
| Politique applicative | Vérifier l’identité, les autorisations, les entrées et les destinations |
| Routeur de contenu | Sélectionner un serveur principal admissible pour le sujet demandé |
| Équilibreur de charge | Choisir une réplique en bon état au sein du serveur principal autorisé |
| Client du fournisseur | Limiter les requêtes ; utiliser des identifiants propres au service |

Les en-têtes de routage ne sont pas des déclarations d’identité. N’utilisez pas les en-têtes générés par le modèle
pour contourner la politique. Un sujet ou un nom de document sélectionne le contexte, pas les privilèges.

## Mettre à l’échelle la décision en toute sécurité

Utilisez des règles de routage explicites avant d’introduire un classificateur basé sur un modèle.
Évaluez les erreurs, la latence et le coût du classificateur par rapport à des requêtes étiquetées. Si un
classificateur ne peut pas faire de choix avec suffisamment de confiance, renvoyez une requête explicitement non prise en charge
ou demandez des précisions au moyen d’une
[requête à plusieurs allers-retours (MRTR)](../mcp-protocol-features/README.md). Dans une
MRTR, le serveur demande des informations et le client réessaie avec la réponse.
N’envoyez pas silencieusement des données sensibles à un autre fournisseur.

Au sein d’un serveur principal autorisé, utilisez la profondeur de file d’attente, la latence et l’état de santé mesurés
pour l’équilibrage. Limitez la concurrence et les tentatives ; un appel d’outil ayant des effets secondaires externes
nécessite l’idempotence avant le basculement. Les disjoncteurs doivent signaler
le service indisponible, et non renvoyer des résultats inventés.

MCP ne fournit plus de session de protocole pour l’affinité. Placez tout état nécessaire
entre les appels dans un serveur principal partagé autorisé et transmettez un
[identifiant généré par le serveur](../mcp-root-contexts/README.md). La découverte et les catalogues d’outils
ne doivent pas varier selon la connexion.

## Exercice

Ajoutez un troisième sujet à la liste d’autorisation, puis testez son routage et le rejet d’une
URL arbitraire. Concevez un serveur principal à deux répliques et précisez son délai d’expiration,
sa limite de concurrence, sa politique de santé et ses règles de nouvelle tentative. L’exemple local ne
mesure pas la charge ni ne met à l’épreuve le basculement distribué ; testez ces aspects dans votre
déploiement avant de vous y fier.

## Vérification et récapitulatif

Un modèle peut-il sélectionner une URL de serveur principal arbitraire dans cet exemple ? Non. L’outil
n’accepte que les sujets `weather` et `security`. Le routage choisit une
destination après les vérifications de politique ; le choix du routage en lui-même ne constitue pas une autorisation.

## Et ensuite

**Précédent :** [contexte explicite](../mcp-root-contexts/README.md) ·
**Suivant :** [appeler directement un modèle](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->