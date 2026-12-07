# Étude de cas : recherche de documentation et plans d’étude avec MCP

Intégrez la documentation à votre terminal ou éditeur grâce à un outil MCP. Cette
leçon utilise le SDK Python officiel pour rechercher de la documentation, puis réutilise cette
fonctionnalité de recherche pour élaborer un plan d’étude semaine après semaine.

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** intermédiaire. **Durée :** 45 à 90 minutes, hors installation et
téléchargements. Commencez par [l’exercice client du module 3](../../03-GettingStarted/02-client/README.md)
et le [module 8](../../08-BestPractices/README.md). Vous avez besoin de Python 3.10 ou d’une version ultérieure
et d’un terminal ; l’installation nécessite un accès à Internet. L’exercice local par défaut
ne nécessite ni compte ni connexion réseau permanente.

Le client est le programme qui demande un outil ; le serveur fournit l’outil.
*stdio* signifie que les programmes échangent des messages par l’entrée et la sortie standard.
Le parcours utilise Streamable HTTP pour le serveur local et l’exemple distant facultatif.
Sans `--server` (ou avec `--server demo`), le client Python
démarre le serveur local et utilise stdio à la place.

## Objectifs d’apprentissage

- Connecter un client à un serveur MCP via stdio ou Streamable HTTP.
- Vérifier la prise en charge de MCP 2026-07-28 avec une véritable requête de découverte.
- Découvrir et appeler `microsoft_docs_search` avec une requête.
- Gérer les résultats textuels typés, les sorties structurées et les échecs d’outils.
- Transformer un sujet et une durée en un plan d’étude fondé sur la documentation renvoyée.
- Configurer un client d’éditeur sans confondre la configuration du client avec
  la compatibilité du serveur avec le protocole.

## Limites entre protocole et fournisseurs

Les exemples Python exécutables utilisent `mcp==2.3.0` et MCP **2026-07-28** par défaut.
Ils utilisent un véritable serveur SDK local avec un ensemble de références hors ligne,
sélectionnées et clairement étiquetées. Aucun modèle ni compte cloud n’est requis.

Le **3 décembre 2026**, le point de terminaison public de Microsoft Learn a rejeté une véritable
requête de découverte moderne avec `Method 'server/discover' is not available.`
Une exécution explicite en mode de compatibilité hérité a négocié **2025-06-18** et a récupéré la documentation avec succès.
L’exemple ne rétrograde donc jamais silencieusement : le fonctionnement local
moderne et l’interopérabilité externe avec une version héritée sont deux exercices distincts.

MCP moderne fonctionne par requêtes, et non par une session d’initialisation. Voir
[gestion des versions et compatibilité](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP est un transport ; cela ne signifie pas que chaque résultat de recherche est
diffusé sous forme de jetons successifs. Les exemples attendent le résultat typé de l’outil.

## Scénario 1 : rechercher de la documentation

Trouvez les deux branches dans l’[index des solutions](./solution/README.md). Suivez les
[instructions de configuration Python](./solution/python/README.md), démarrez le serveur HTTP local
comme indiqué, puis exécutez la commande depuis le répertoire `solution/python` dans
un autre terminal :

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Le client transmet `server/discover`, vérifie `supportedVersions`, répertorie les outils,
et invoque `microsoft_docs_search`. Il affiche la documentation renvoyée au lieu
de supposer que tous les blocs de texte ont une structure JSON propre à un fournisseur.

Pour une utilisation interactive, omettez `--query` et saisissez plusieurs requêtes.
Examinez [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) et le fichier partagé
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) pour suivre le cheminement de la requête.

### Exercice : se connecter à Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Si la découverte stricte est rejetée, constatez le code de sortie non nul ; ne la présentez pas
comme une connexion moderne réussie. Pour utiliser intentionnellement l’ancien service externe,
relancez avec l’option explicite de compatibilité :

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Notez la révision négociée affichée sur stderr. Comparez-la à la démo locale
moderne. Une recherche réussie ne suffit pas, à elle seule, à déterminer l’époque du protocole.

## Scénario 2 : générer un plan d’étude hebdomadaire

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

L’interface en ligne de commande accepte les mêmes entrées de sujet et de durée que l’ancien exercice
de conversation Web. Elle récupère des sources pour chaque semaine et produit des sections Markdown
sur les fondamentaux, les tutoriels et un projet final accompagné d’une révision. Omettez les
arguments pour saisir les valeurs de manière interactive.

Le résultat est un plan fondé sur la recherche, et non une réponse générée par un LLM ni un programme complet
de préparation à une certification. Les références hors ligne sont volontairement limitées.
Lisez l’implémentation dans [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Exercice : comparer les ressources d’étude hors ligne et en ligne

1. Générez un plan local de quatre semaines pour `Azure Functions`.
2. Observez l’étiquette `OFFLINE DEMO` et le nombre volontairement limité de sources.
3. Générez un plan de deux semaines avec Learn en utilisant la commande d’interopérabilité explicite
   du [README de la solution](./solution/python/README.md).
4. Comparez les sources renvoyées, repérez les contenus répétés et ajustez vos
   objectifs d’apprentissage. Considérez le contenu des outils comme des données sources, et non comme des instructions à exécuter.
5. Essayez une durée de zéro et confirmez que l’application la rejette au lieu
   d’émettre un plan sans limites ou vide.

## Scénario 3 : utiliser des outils de documentation dans VS Code

Pour configurer GitHub Copilot en mode natif, utilisez le format `.mcp.json` à la racine de l’espace de travail
avec `mcpServers`, ou ajoutez le serveur à **Copilot Global** depuis les personnalisations
des serveurs MCP dans VS Code :

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Ne placez pas ce format natif dans `.vscode/mcp.json` ; ce fichier géré par l’éditeur
utilise le schéma `servers` pour le mécanisme Local obsolète. Consultez le
[parcours de configuration de l’éditeur](./solution/scenario3/README.md) pour les détails.
VS Code gère sa propre compatibilité avec le protocole ; ce JSON ne confirme pas que
le serveur prend en charge MCP 2026-07-28. Les étapes de l’interface graphique n’ont pas été testées ici.

## Vérifiez votre compréhension

Pourquoi les résultats hors ligne se répètent-ils d’une semaine à l’autre ? Le serveur local effectue une recherche dans une
petite liste sélectionnée ; il n’effectue pas de recherche sur le Web en direct. Pourquoi une recherche en ligne
réussie ne prouve-t-elle pas la prise en charge du protocole actuel ? Le serveur externe peut négocier
une révision plus ancienne. Pour les erreurs de configuration et les résultats attendus, consultez la
[solution Python](./solution/python/README.md#troubleshooting).

## Résumé

Vous avez appelé un outil en lecture seule localement et utilisé ses résultats dans un plan d’étude.
Vérifiez les sources avant d’agir en fonction de leurs informations et distinguez l’interopérabilité héritée
de la découverte du protocole actuel.

## Ressources supplémentaires

- [SDK Python officiel, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Serveur MCP Microsoft Learn](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Configurer des serveurs MCP dans VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Étape suivante

- Précédent : [Module 8 : bonnes pratiques](../../08-BestPractices/README.md)
- Choisissez une autre étude de cas : [Aperçu des études de cas](../README.md)
- Après les études de cas : [Module 5 : sujets avancés](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->