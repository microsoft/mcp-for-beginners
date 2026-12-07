# Recherche dans la documentation et plans d’étude avec MCP

Utilisez le SDK Python MCP officiel pour rechercher de la documentation et élaborer un
plan d’étude semaine par semaine. Les deux scénarios en ligne de commande s’exécutent par défaut sur un véritable serveur
MCP local, sans identifiants ni accès réseau après l’installation.
Les mêmes clients prennent en charge les points de terminaison HTTP Streamable distants.

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Cette solution prend en charge le [cas de documentation](../../README.md), un
exercice intermédiaire estimé à 45–90 minutes, sans compter la configuration. Terminez
d’abord [l’introduction du client](../../../../03-GettingStarted/02-client/README.md).
Le client demande une recherche ; le serveur local fournit un petit
ensemble de références sélectionnées. La procédure ci-dessous se connecte au serveur local
via Streamable HTTP en utilisant `--server`. Sans `--server` (ou avec
`--server demo`), le client démarre le serveur local et communique via
l’entrée et la sortie standard (stdio).

## Prérequis et installation

Utilisez Python 3.10 ou une version ultérieure. Cet exemple a été testé avec Python 3.13.17 et
`mcp==2.3.0`. Depuis ce répertoire :

```shell
python -m venv .venv
```

Activez l’environnement :

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Aucun modèle Azure OpenAI, identifiant Azure ou déploiement payant n’est requis.

## Démarrer le serveur hors ligne

Depuis ce répertoire, démarrez la démo sur l’adresse de bouclage dans un terminal où l’environnement est activé :

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Laissez-le fonctionner pendant les exercices, et exécutez les commandes client ci-dessous dans un
deuxième terminal activé dans le même répertoire. Arrêtez le serveur avec Ctrl+C
une fois terminé. La boucle locale n’accepte les connexions que depuis votre machine ; cette démo
n’a pas d’authentification et ne constitue pas un déploiement de production.

## Scénario 1 : Rechercher dans la documentation

Effectuer une recherche interactive :

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Entrez `Azure Functions`, `Key Vault` ou `MCP` ; entrez `exit` ou `quit` pour arrêter.
Pour une requête unique reproductible :

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Le serveur `demo_server.py` expose l’outil `microsoft_docs_search` à l’aide de
`MCPServer`. Il effectue une recherche dans un petit ensemble de références sélectionnées et indique
que chaque réponse est `OFFLINE DEMO` ; il ne prétend pas récupérer du contenu Learn en direct.
Un sujet sans correspondance génère un message explicite « Aucune référence locale ne correspond ».
Pour la commande à requête unique, attendez-vous à `MCP 2026-07-28: server discovery verified.`
et à un résultat `OFFLINE DEMO` contenant l’URL de présentation d’Azure Functions.

## Scénario 2 : Générer un plan d’études

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Omettez les arguments pour saisir le sujet et la durée de manière interactive. La durée est
limitée à 1 à 12 semaines afin de limiter les requêtes distantes. Le client recherche
des notions fondamentales la première semaine, des tutoriels les semaines intermédiaires et un projet/une révision
la dernière semaine. Un plan d’une semaine commence par les notions fondamentales.

La sortie comprend une section par semaine ainsi que le contenu de la documentation de l’outil,
y compris les URL des sources. Il s’agit d’un plan déterministe basé sur la recherche, **et non**
d’une réponse générée par un LLM ni d’un programme de certification vérifié. Les résultats peuvent se chevaucher
d’une semaine à l’autre ; la démo hors ligne ne comporte délibérément que quelques références. Consultez
les sources et adaptez les exercices à vos objectifs d’apprentissage.
Pour la commande ci-dessus, vérifiez la présence de `# Study plan: Azure Functions` et des sections
`## Week 1` à `## Week 4`. Une valeur de zéro semaine est rejetée avant la connexion.

## Dépannage

- **`No module named mcp`:** Activez l’environnement virtuel et relancez les
  commandes d’installation ci-dessus avec le même exécutable `python`.
- **L’activation est bloquée dans PowerShell :** Exécutez directement l’interpréteur de
  l’environnement virtuel avec `-m pip` pour l’installation et pour les commandes du serveur
  et du client ci-dessus, en remplaçant `python` par `.\.venv\Scripts\python.exe`.
- **Aucune référence locale ne correspond :** Essayez `Azure Functions`, `Key Vault` ou `MCP`.
  La démo hors ligne ne recherche pas de sujets arbitraires.
- **La découverte à distance échoue :** Vérifiez l’URL et la révision prise en charge par le fournisseur.
  N’utilisez `--legacy-server` délibérément que pour un point de terminaison plus ancien ; cela ne
  prouve pas la prise en charge du protocole actuel.
- **L’outil de recherche est manquant :** Vérifiez que le serveur sélectionné expose
  `microsoft_docs_search` ; les serveurs MCP ne fournissent pas tous cet outil.
- **La découverte locale via stdio expire :** Sous Windows avec Python 3.13.14 et
  `mcp==2.3.0`, la démo par défaut a expiré pendant `server/discover` dans un
  environnement. Définir `$env:PYTHONUNBUFFERED = "1"` dans PowerShell a permis
  à certains appels stdio de réussir dans cet environnement, sans toutefois éliminer tous les
  délais d’expiration. Utilisez plutôt le [serveur HTTP loopback](#start-the-offline-server)
  si un appel échoue encore. Les résultats peuvent varier selon les configurations.

## Serveurs distants modernes

Sélectionnez votre propre point de terminaison moderne avec `--server` :

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Le [serveur hors ligne](#start-the-offline-server) ci-dessus en est un exemple. Gardez-le
lié à l’interface de bouclage ; il n’a aucune authentification.

Le client utilise explicitement **MCP 2026-07-28**. Il transmet `server/discover`,
valide le `supportedVersions` du serveur, adopte ce résultat, répertorie les outils, puis
appelle `microsoft_docs_search`. Le mode date du SDK peut à lui seul amorcer la découverte
localement ; le `send_discover` explicite est donc important lors de la vérification d'un serveur.
Il n'existe pas de négociation `initialize` moderne. Le SDK fournit des métadonnées par requête
et des en-têtes de routage HTTP, dont `Mcp-Method` et `Mcp-Name` pour les appels d'outils.

Une découverte rejetée échoue avec un code de sortie de processus non nul. Le client ne
rétrograde jamais automatiquement. Le contenu textuel n'est pas présumé être du JSON ; les résultats
uniquement structurés sont sérialisés, et les erreurs d'outil, les résultats vides et le contenu non textuel
non pris en charge échouent explicitement au lieu de devenir un plan d'étude réussi.

## Microsoft Learn : interopérabilité explicite avec les systèmes hérités

Le **3 décembre 2026**, une véritable requête du SDK vers
`https://learn.microsoft.com/api/mcp` a renvoyé
`Method 'server/discover' is not available.` La recherche en direct et un plan sur deux semaines
n’ont réussi qu’avec une interopérabilité héritée explicite, en négociant **2025-06-18**.
Cela ne prouve pas que le service externe prend en charge MCP 2026-07-28.

Les [observations du fil du 5 décembre](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
conservent l’erreur de découverte moderne et une liste distincte de handshake/catalogue
ancienne. Elles ont de nouveau été observées le 2025-06-18, sans appeler aucun outil. Ces captures datées
complètent, plutôt que remplacent, l’observation du 3 décembre.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Il s'agit d'appels réseau en lecture seule. `--legacy-server` affiche la révision effectivement négociée
sur stderr et nécessite un point de terminaison explicitement sélectionné. Utilisez-le uniquement lorsque
vous comptez tester un ancien serveur externe, et non certifier la prise en charge des versions modernes.
Lorsque le fournisseur effectue une mise à niveau, supprimez l'indicateur et relancez la vérification stricte de la découverte.
Aucune clé d'API ni aucun compte Azure n'est nécessaire pour ces requêtes Learn.

## Validation hors ligne reproductible

Depuis la racine du dépôt, après avoir installé les dépendances de cet exemple :

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Les tests lancent de véritables instances de `MCPServer`, utilisent le `Client` installé et
injectent uniquement la sortie du fournisseur de documentation. Les tests HTTP examinent les requêtes réellement
envoyées via la boucle locale : découverte, liste/appel des outils, métadonnées de version,
`Mcp-Method`, `Mcp-Name` et absence de poignée de main d’initialisation ou d’en-tête de session.
Ils testent également les sous-processus de l’interface de ligne de commande, le comportement par défaut de stdio, le contenu
hebdomadaire, les limites de saisie et la propagation des erreurs. Ils ne contactent aucun service cloud.

Les tests hors ligne ne démontrent pas que VS Code, les fournisseurs authentifiés ou
les déploiements cloud tiers prennent en charge la révision cible.

## Scénario 3 : Documentation dans l’éditeur

Pour la configuration native de Copilot, consultez l'exemple `mcpServers` dans le
[guide pas à pas dans l’éditeur](../scenario3/README.md). Le fichier de
[configuration](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) utilise le format `servers` géré par l’éditeur
uniquement pour assurer la compatibilité avec les harnais Local existants ; ne l’utilisez pas comme
`.mcp.json` à la racine de l’espace de travail. VS Code gère lui-même la compatibilité du protocole, donc
la configuration seule ne confirme pas la prise en charge de la révision cible.

## Sources

- [SDK Python officiel en v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Implémentation du client](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implémentation de la découverte de session](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Gestion des versions MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Serveur MCP Microsoft Learn](https://github.com/MicrosoftDocs/mcp)

## Quelle est la suite

Retournez à l’[étude de cas](../../README.md#check-your-understanding) pour comparer
les recherches locales et distantes, ou essayez la [branche VS Code facultative](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->