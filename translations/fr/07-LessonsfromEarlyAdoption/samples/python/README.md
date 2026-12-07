# Exécuter les scénarios illustratifs

Cette application locale met en pratique la recherche de références pour le soutien à la clientèle,
la recherche de cas de formation en santé et les calculs financiers au moyen du
SDK Python officiel de MCP. Tous les exemples de données sont fictifs. Elle n’appelle aucun modèle,
n’envoie aucun ticket, n’accède à aucun dossier médical électronique (DME), ne prend aucune
décision financière et n’utilise aucun service externe.

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Il s’agit de l’exercice local associé à [Leçons tirées des premières adoptions](../../README.md).
Prévoyez 10 à 15 minutes pour l’exécuter et l’inspecter, sans compter l’installation de Python et
le téléchargement des dépendances.

La leçon parente explique stdio, JSON-RPC, les schémas et d’autres termes MCP.
En Python, un décorateur enregistre une fonction auprès du serveur, et un modèle
Pydantic décrit et valide les données structurées.

## Objectifs d’apprentissage

- Exécuter le client et identifier les résultats de ses trois outils synthétiques.
- Expliquer pourquoi l’invite récupérée ne garantit pas à elle seule une révision humaine.

## Prérequis

- Python 3.10 ou ultérieur ; la version de référence de l’exemple est CPython `3.13.17`.
- `mcp==2.3.0`, épinglé dans `requirements.txt`.
- `pytest==9.2.0` pour les tests, épinglé dans `requirements-test.txt`.

Les versions du SDK et du protocole sont distinctes.

## Installer et exécuter

Ouvrez un terminal à la racine du dépôt, puis accédez au répertoire de l’exemple :

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

Dans PowerShell sur Windows :

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

Sur macOS ou Linux, accédez à `07-LessonsfromEarlyAdoption/samples/python`,
utilisez `python3` pour créer l’environnement, exécutez `export PYTHONUNBUFFERED=1` et
remplacez `.\.venv\Scripts\python.exe` par `./.venv/bin/python`.
Aucun identifiant n’est requis. Le client lance et ferme un sous-processus stdio ;
il ne laisse pas de service réseau à l’écoute.

En cas d’exécution réussie, le client émet du JSON contenant ces valeurs, parmi
d’autres champs :

| Champ | Valeur attendue |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

La commande de test devrait se terminer avec un nombre non nul de tests réussis et aucune
défaillance. Le client appelle les trois outils, lit la ressource et récupère
l’invite de révision en une seule exécution ; il n’appelle pas de modèle.

Exécutez directement `server.py` uniquement lors de la connexion d’un client MCP stdio. Il attend
du JSON-RPC sur stdin ; ce n’est pas une application de terminal interactive. N’affichez jamais
de diagnostics sur stdout, car ce flux transporte les messages du protocole.

## Dépannage

- **Python est introuvable :** Installez Python et rouvrez le terminal ; utilisez
  `python --version` (ou `python3 --version` sur macOS/Linux) pour vérifier.
- **Impossible d’installer une dépendance :** Vérifiez l’accès réseau et la disponibilité
  des paquets, puis relancez la commande d’installation dans le répertoire de l’exemple. Les
  fichiers de prérequis épinglent les dépendances directes, mais pas toutes les dépendances transitives.
- **Un module est introuvable :** Exécutez les commandes d’installation et du client avec le
  Python de l’environnement virtuel, et non avec l’interpréteur système.
- **Le serveur semble attendre :** Arrêtez un lancement direct de `server.py` avec
  Ctrl+C et exécutez plutôt `client.py`. Le serveur attend des messages de protocole sur
  stdin, et non des commandes saisies.
- **`server/discover` expire :** Vérifiez que `PYTHONUNBUFFERED=1` est défini dans le
  terminal et réessayez avec le client. Rien ne garantit que cela aidera : le SDK ne
  transmet pas cette variable au sous-processus du serveur, et des délais d’attente se sont produits même
  lorsqu’elle était définie. Si le problème persiste, consignez l’erreur complète, la version de Python
  et les versions des paquets installés. Les dépendances transitives non épinglées peuvent différer
  d’une installation à l’autre.
- **Un test échoue ou la sortie diffère :** Vérifiez les versions de Python et du SDK
  installé et lisez l’erreur signalée.

## Lire l’implémentation

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) enregistre des outils, une ressource et une invite à l’aide des
décorateurs `MCPServer`. Les modèles Pydantic génèrent des schémas de sortie structurés pour les outils.
Les types `Literal` de Python limitent les entrées de soutien et de santé à des valeurs
spécifiques ; les schémas sous forme de chaînes décimales encadrent les entrées financières. Le serveur renvoie
des erreurs explicites pour les entrées invalides. Les annotations des outils décrivent leur comportement,
mais n’accordent ni ne font respecter les autorisations.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) utilise le propre `sys.executable` de l’environnement pour le
sous-processus. Dans ce SDK, seul le mode client épinglé fournit une découverte synthétique ;
il envoie donc explicitement `server/discover`, valide les versions renvoyées
et adopte le résultat réel. Aucune découverte mise en cache n’est acceptée comme preuve.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) couvre les deux sujets de soutien,
le cas de santé, toutes les primitives annoncées, les limites exactes de perte et d’arrondi,
les arguments invalides, `-32602` de ressource manquante, le client documenté,
les métadonnées brutes des résultats modernes et `-32022` de version non prise en charge.

## Provenance et limites

L’enregistrement suit le code source officiel à
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849` :

- [Exemple d’outil et de ressource](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Exemple d’invite](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Implémentation du client](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implémentation de la découverte et de l’adoption](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Les données de domaine et les calculs sont des exemples pédagogiques originaux, et non des copies
d’implémentations destinées à la clientèle ou de modèles cliniques/financiers. Seul stdio local a été
testé. HTTP, l’authentification, le déploiement, le routage de modèles, la conformité, les serveurs externes
et l’exécution sur des systèmes autres que Windows n’ont pas été testés. La compatibilité historique
du SDK n’est ni désactivée ni couverte par ces tests.

## Résumé et prochaines étapes

Revenez aux [trois scénarios](../../README.md#three-illustrative-scenarios)
et comparez leurs descriptions avec la sortie. L’exemple récupère des données synthétiques
et une invite de révision ; il n’impose aucune approbation et n’appelle aucun modèle. Ensuite,
essayez le questionnaire de la leçon parente.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->