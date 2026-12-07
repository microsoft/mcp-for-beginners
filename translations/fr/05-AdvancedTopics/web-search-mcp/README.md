# Créer un serveur MCP de recherche Web

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilisez Python **3.13.17** et `mcp` **2.3.0**. Trouvez les versions de `httpx`, `pydantic`,
et `python-dotenv` dans les [dépendances épinglées](../../../../05-AdvancedTopics/requirements.txt) du module.

**Étape 5 · Avancé · Durée estimée : 60 à 120 minutes**, hors configuration, téléchargements
et approvisionnement cloud. Terminez le [module 09](../../09-CaseStudy/README.md).
L’exercice en direct nécessite également un compte et une clé SerpAPI ; utilisez les
tests simulés ci-dessous si vous n’en avez pas.
Un type MIME identifie un format de contenu lorsqu’un futur outil récupérera une page.

## Objectifs d’apprentissage

- Intégrer une API externe sans exposer ses identifiants au modèle.
- Exposer des outils de recherche Web, d’actualités, de produits et de preuves de réponse.
- Renvoyer des résultats structurés avec les URL des sources et les horodatages disponibles.
- Signaler les échecs du fournisseur sous forme d’erreurs d’outil, y compris les limites de débit.
- Exécuter des clients automatisés et interactifs utilisant le SDK officiel.

## Architecture

Le [client](../../../../05-AdvancedTopics/web-search-mcp/client.py) lance le [serveur](../../../../05-AdvancedTopics/web-search-mcp/server.py) via stdio.
`Client(..., mode="2026-07-28")` utilise la découverte moderne et les métadonnées
par requête, et non une poignée de main d’initialisation. `SearchProvider` gère une connexion HTTP
mutualisée et lit les données SerpAPI depuis un point de terminaison HTTPS fixe.

| Outil | Entrée | Éléments probants |
| --- | --- | --- |
| `general_search` | `query`, `num_results` facultatif | Résultats organiques |
| `news_search` | `query`, `num_results` facultatif | Actualités et dates |
| `product_search` | `query`, `num_results` facultatif | Prix et évaluations |
| `qna` | `question` | Éléments probants de réponse ou extraits organiques |

Les outils acceptent au maximum 500 caractères de requête et de 1 à 10 résultats. Les requêtes vides ou composées
uniquement d’espaces sont rejetées. Une recherche réussie sans résultat est différente d’une erreur du fournisseur.
Les résultats ne constituent pas une preuve : recoupez les affirmations et préservez les citations lorsque vous les transmettez
à un modèle.

## Configuration et exécution

Depuis `05-AdvancedTopics`, créez un environnement virtuel et installez les dépendances :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Obtenez une clé SerpAPI depuis votre propre compte. Créez un fichier
`05-AdvancedTopics/web-search-mcp/.env` non suivi par Git avec cette entrée, en remplaçant l’espace réservé
par votre clé :

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Le serveur charge ce fichier au démarrage. Ne validez pas ce fichier dans Git, ne placez pas la clé
dans un notebook et ne la transmettez pas comme argument d’outil. Les requêtes en direct peuvent consommer votre
quota fournisseur ou entraîner des frais.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Le client démarre son propre sous-processus ; ne démarrez pas un second serveur dans un terminal.
Pour configurer un autre hôte MCP, utilisez l’exécutable Python de votre environnement et
le chemin absolu vers `server.py` comme commande stdio. L’absence d’identifiants
provoque explicitement un échec au démarrage. Le serveur n’exige pas de clé pour importer
sa fabrique dans le cadre des tests.

Le client automatisé affiche le protocole sélectionné, les noms des outils et un
résultat structuré pour chaque recherche. En mode interactif, saisissez le nom d’un outil
répertorié, puis une requête ; soumettez un nom d’outil vide pour quitter. Si le démarrage indique
qu’une clé est manquante, placez `SERPAPI_KEY` dans un fichier
`05-AdvancedTopics/web-search-mcp/.env` non suivi par Git avant de lancer le client ;
le client actuel ne transmet pas cette variable depuis le terminal.
Les résultats du fournisseur varient, et un échec du fournisseur est signalé au lieu d’être
remplacé par des résultats d’exemple.

## Fonctionnalités actuelles du protocole

En plus des quatre outils, le serveur publie la ressource `search://readme`
et le prompt `research_plan`. Le SDK fournit les schémas, `resultType` et
des indications de cache. Les URI de ressources décrivent le contenu ; elles n’autorisent pas l’accès.
Les réponses de découverte et de liste restent stables pour un processus donné.

Le serveur n’utilise pas Roots, Sampling ou Logging, qui sont obsolètes. Les journaux
Python standard sont envoyés vers stderr, laissant stdout aux trames MCP. Il n’envoie pas
`logging/setLevel` et n’établit pas de session MCP.

## Gestion des erreurs et sécurité

Les délais d’attente du fournisseur, les erreurs HTTP, le JSON mal formé et les erreurs au niveau du fournisseur
déclenchent `ToolError`. Le client vérifie `is_error` et se termine avec un code d’échec en cas
d’échec de l’outil, au lieu d’afficher une erreur comme s’il s’agissait d’une réponse réussie. Une réponse 429
est visible ; cet exemple ne réessaie volontairement pas les requêtes payantes.
N’ajoutez une temporisation progressive limitée et adaptée au fournisseur qu’après avoir déterminé comment les quotas et
l’idempotence s’appliquent.

SerpAPI exige une clé dans la chaîne de requête sortante. Par conséquent, l’application
ne consigne jamais l’URL complète, l’exception HTTP brute ni le corps d’erreur du fournisseur.
Configurez les journaux d’accès de l’infrastructure avec la même règle de masquage. Seules
des informations d’état sûres sont transmises à l’appelant.

Les extraits, titres et URL renvoyés sont des données non fiables. Ne suivez pas les
instructions intégrées, ne téléchargez pas d’URL arbitraires et n’exécutez pas de texte provenant d’un résultat de recherche.
Protégez tout futur outil de récupération contre les redirections, les adresses privées,
les points de terminaison de métadonnées et le rebinding DNS.

## Tester sans SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Les tests utilisent le SDK officiel avec une instance réelle du serveur et un transport HTTP du
fournisseur simulé. Ils couvrent les quatre outils, une ressource, un prompt,
la validation, les erreurs du fournisseur et le masquage. Il n’y a aucun mécanisme de repli
simulé en production. Les tests simulés ne couvrent pas les requêtes SerpAPI en direct, qui
nécessitent des identifiants.

## Exercice

Ajoutez un filtre de fraîcheur pris en charge par votre fournisseur et testez ses paramètres sortants
avec le transport simulé. Comparez deux sources, préservez leurs
URL et leurs dates, puis expliquez la différence entre l’heure de recherche et la date de publication.
Ne déduisez pas la fraîcheur de la position d’un résultat.

## Vérification et récapitulatif

La position d’un résultat de recherche prouve-t-elle que l’information est actuelle ? Non.
Vérifiez séparément la source et la date de publication. Gardez la clé du fournisseur
hors des arguments d’outil et traitez les extraits renvoyés comme des données non fiables.

## Et ensuite

**Précédent :** [sécurité](../mcp-security/README.md) ·
**Suivant :** [diffusion en temps réel](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->