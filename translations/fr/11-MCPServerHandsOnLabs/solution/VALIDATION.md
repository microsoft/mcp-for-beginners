# Éléments de validation

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Date de validation : **2026-12-03 UTC**. Environnement : Windows x64, environnement virtuel
**CPython 3.13.17** isolé, **mcp 2.3.0** officiel.

## Reproduire les vérifications

Depuis `11-MCPServerHandsOnLabs/solution`, utilisez :

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

L’environnement virtuel a été créé avec l’interpréteur CPython 3.13.17
sélectionné. Les dépendances ont été installées avec succès à l’aide de pip standard et de
la vérification des certificats, après l’échec de la négociation TLS de téléchargement de paquets d’uv.
Aucun paquet global ni indicateur de contournement TLS n’a été utilisé.

## Éléments observés

| Vérification | Résultat et limites |
| --- | --- |
| Restauration des dépendances | RÉUSSIE dans un nouvel environnement isolé utilisant les exigences épinglées |
| Suite pytest par défaut | RÉUSSIE : **39 réussis, 1 ignoré**, avec les avertissements traités comme des erreurs (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`) ; aucun avertissement de dépréciation du SDK ne subsiste |
| Cohérence des dépendances | RÉUSSIE : `python -m pip check` ne signale aucune exigence problématique |
| Compilation Python | RÉUSSIE : le code source d’exécution et les tests compilent |
| Lint Markdown | RÉUSSI : markdownlint-cli2 0.24.2, 17 fichiers Markdown, aucun problème ; les lignes longues des tableaux et du code sont exemptées par la configuration ciblée du module |
| Exemples PowerShell | RÉUSSIS : tous les blocs PowerShell ont été analysés avec l’analyseur PowerShell natif ; les commandes externes n’ont pas été exécutées au seul motif qu’elles sont analysables |
| Routage des outils du SDK officiel | RÉUSSI pour les cinq outils, les deux modes de recherche, la validation, les magasins refusés, l’annulation et les cas d’erreur de dépendance ; la découverte explicite sur le protocole valide/adopte la réponse du serveur et vérifie la version sélectionnée |
| JSON-RPC sur Stdio | RÉUSSI : découverte, types de résultats requis, erreur de version non prise en charge `-32022`, erreur de ressource manquante `-32602`, MRTR, journalisation de l’opérateur sur stderr et aucune notification de journal du protocole même lorsque `logLevel` est fourni |
| Limite de la base de données | RÉUSSIE avec un pool injecté : contexte de locataire propre à la transaction, valeurs SQL liées, annulation de la transaction/libération en cas d’erreurs et d’annulation |
| Limite du fournisseur | RÉUSSIE avec un client HTTP réel et un transport injecté : déploiement, portée, corps de requête, validation des vecteurs et échecs expurgés |
| Exemples de documents | Les extraits de code source Python et les vérifications de syntaxe/structure SQL et de configuration sont exécutés dans la suite pytest par défaut ; il ne s’agit pas d’une exécution sur des services externes |
| Inspector 2.17.0 | RÉUSSI : `tools/list` et `tools/call` modernes pour les cinq outils contre l’application/routeur stdio réel avec des dépendances externes réservées aux tests |

Inspector a été compilé à partir du code source officiel de la version 2.17.0 à
`2069a1a4d8c777360621f4c90c04017012bd5fae`, à l’aide de Node.js **26.14.0**.
Il s’agit d’une **preuve d’interopérabilité de compilation à partir des sources**, et non de l’affirmation que
l’artefact npm publié a été installé. L’invocation de l’interface de ligne de commande a utilisé l’interpréteur Python de l’application et

`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern` et
`--connect-timeout 15000`. Chaque outil a ensuite été appelé avec `--method tools/call`,
son `--tool-name` et un `--tool-args-json` explicite.

Le SDK marque son utilitaire de notification de journal comme obsolète (SEP-2577). L’application
ne l’appelle plus : l’outil de rapport journalise un nombre de lignes assaini
via le module `logging` de Python vers stderr. Avant ce changement, la suite
émettait quatre messages `MCPDeprecationWarning` provenant de l’appel à l’utilitaire ; avec
les avertissements traités comme des erreurs, elle réussit désormais sans problème. Le test de protocole stdio vérifie
qu’aucun `notifications/message` n’est envoyé, même si une requête fournit
`io.modelcontextprotocol/logLevel`, que la ligne stderr apparaît et qu’aucune
modification persistante du niveau de journalisation n’existe.

### Nouvelle validation du changement de journalisation le 2026-12-04

La suite a été relancée le 2026-12-04 UTC avec CPython 3.13.17 et le fichier
`mcp 2.3.0` épinglé. `httpx2` a résolu la version **2.16.2** plutôt que la version épinglée
**2.17.0** : l’index de paquets accessible s’arrêtait à la version 2.16.2 et l’hôte des fichiers PyPI
a échoué à la négociation TLS depuis cette machine. `mcp 2.3.0` exige seulement
`httpx2>=2.10.0`, mais la version exacte **2.17.0 est NON VÉRIFIÉE** ici. Aucun
indicateur de contournement TLS ni aucune installation globale n’a été utilisé. Inspector n’a **pas** été relancé pour
ce changement de journalisation ; les éléments de preuve Inspector ci-dessus lui sont antérieurs.

## Régression de la découverte en mode fixe

Le SDK 2.3.0 précharge une découverte synthétique pour `Client(mode="2026-07-28")` ;
`session.discover()` peut la renvoyer sans envoyer de requête. L’exemple et les
tests de protocole appellent désormais `send_discover("2026-07-28")`, valident la réponse brute
en tant que `DiscoverResult`, l’adoptent et vérifient `session.protocol_version`.

La nouvelle régression du point d’entrée de l’exemple échouait avec le client d’origine :
elle n’observait aucune requête de découverte. Elle réussit avec le client corrigé grâce au
routage réel du SDK. Les vérifications ciblées du protocole, de stdio et des documents ont obtenu
**24 réussites** (à l’époque avec quatre avertissements de l’utilitaire de journalisation du SDK, supprimés depuis) :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

La suite complète a été relancée avec le résultat ci-dessus. Les éléments de preuve Inspector antérieurs
restent indépendants ; Inspector n’a pas été relancé pour cette correction du client Python.

## Éléments explicitement non vérifiés

- **PostgreSQL/pgvector/RLS en direct :** aucune base de données de test configurée et initialisée.
  `test_live_database.py` effectue explicitement une omission sans `TEST_DATABASE_URL`.
  Les simulations et l’analyseur SQL ne sont pas considérés comme une preuve de RLS.
- **Foundry :** aucun point de terminaison actif, déploiement ou identifiant Azure ; ingestion réelle,
  autorisation du fournisseur, qualité de similarité, latence et comportement des quotas non vérifiés.
- **VS Code :** aucune interaction avec l’application de bureau ni aucun test d’interopérabilité avec la version exacte de l’hôte.
- **Conteneurs :** aucune compilation/exécution Docker ni validation de l’image de base/de la plateforme.
- **Cloud :** aucun déploiement Azure, test du serveur d’autorisation/de la passerelle HTTP,
  de haute disponibilité/basculement PostgreSQL, de réception par Application Insights ou de mesure des coûts cloud.
- **Charge/sauvegarde :** aucun test de performance à l’échelle de la production ni test réel de sauvegarde/restauration.

Il s’agit d’exercices d’acceptation externes avec des prérequis clairs, et non de raisons
de laisser l’application MCP exécutable sur un protocole plus ancien. La
[carte de la leçon et du code source](../README.md) distingue l’implémentation du travail guidé
de l’opérateur.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->