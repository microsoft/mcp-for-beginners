# Éléments de validation

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Date de validation : **2026-12-03 UTC**. Environnement : Windows x64, isolé
**CPython 3.13.17** environnement virtuel, version officielle **mcp 2.3.0**.

## Reproduire les vérifications

Depuis `11-MCPServerHandsOnLabs/solution`, exécutez :

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

L’environnement virtuel a été créé à l’aide de l’interpréteur CPython 3.13.17 sélectionné.
Les dépendances ont été installées correctement avec pip standard et la vérification des certificats, après l’échec de la négociation TLS d’uv lors du téléchargement des paquets.
Aucun paquet global ni indicateur de contournement TLS n’a été utilisé.
Aucun paquet global ni indicateur de contournement TLS n’a été utilisé.

## Éléments observés

| Vérification | Résultat et limites |
| --- | --- |
| Restauration des dépendances | RÉUSSI dans un nouvel environnement isolé avec les exigences épinglées |
| Suite pytest par défaut | RÉUSSI : **39 réussis, 1 ignoré**, avec les avertissements traités comme des erreurs (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); il ne reste aucun avertissement de dépréciation du SDK |
| Cohérence des dépendances | RÉUSSI : `python -m pip check` ne signale aucune exigence non satisfaite |
| Compilation Python | RÉUSSIE : le code source d’exécution et les tests compilent |
| Vérification Markdown | RÉUSSIE : markdownlint-cli2 0.24.2, 17 fichiers Markdown, aucun problème ; les longues lignes de code des tableaux/sont exemptées par la configuration ciblée du module |
| Exemples PowerShell | RÉUSSIS : tous les blocs PowerShell ont été analysés avec l’analyseur PowerShell natif ; les commandes externes n’ont pas été exécutées simplement parce qu’elles sont analysables |
| Routage des outils du SDK officiel | RÉUSSI pour les cinq outils, les deux modes de recherche, la validation, les magasins refusés, l’annulation et les cas d’erreur de dépendance ; la découverte explicite valide/l’adoption de la réponse du serveur et vérifie la version sélectionnée |
| JSON-RPC sur stdio | RÉUSSI : découverte, types de résultats requis, erreur de version non prise en charge `-32022`, erreur de ressource manquante `-32602`, MRTR, journalisation de l’opérateur sur stderr et aucune notification de journal de protocole, même lorsque `logLevel` est fourni |
| Limite de la base de données | RÉUSSIE avec un pool injecté : contexte de locataire local à la transaction, valeurs SQL liées, annulation de la transaction/libération en cas d’erreur et d’annulation |
| Limite du fournisseur | RÉUSSIE avec un client HTTP réel et un transport injecté : déploiement, portée, corps de requête, validation des vecteurs et erreurs expurgées |
| Exemples de documents | Extraits de code source Python et SQL/syntaxe de configuration/vérifications de structure exécutées dans la suite pytest par défaut ; il ne s’agit pas d’une exécution sur un service externe |
| Inspector 2.17.0 | RÉUSSI : versions modernes `tools/list` et `tools/call` pour les cinq outils via le routeur stdio réel de l’application/avec des dépendances externes réservées aux tests |

Inspector a été construit à partir du code source officiel de la version 2.17.0, disponible
`2069a1a4d8c777360621f4c90c04017012bd5fae`, à l’aide de Node.js **26.14.0**.
Il s’agit d’ **éléments prouvant l’interopérabilité avec une compilation à partir des sources**, et non d’une affirmation selon laquelle l’artefact npm
publié a été installé. L’invocation de la CLI a utilisé l’interpréteur Python de l’application et
et
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, et
`--connect-timeout 15000`. Chaque outil a ensuite été appelé avec `--method tools/call`,
son `--tool-name`, ainsi qu’avec un `--tool-args-json`.

Le SDK marque comme obsolète son utilitaire de notification de journal (SEP-2577). L’
application ne l’appelle plus : l’outil de rapport journalise un nombre de lignes assaini
via le module `logging` de Python sur stderr. Avant cette modification, la suite
produisait quatre `MCPDeprecationWarning` messages issus de l’appel à cet utilitaire ; avec
les avertissements traités comme des erreurs, elle réussit désormais sans problème. Le test du protocole stdio vérifie
qu’aucun `notifications/message` n’est envoyé, même lorsqu’une requête fournit
`io.modelcontextprotocol/logLevel`, que la ligne stderr apparaît et qu’aucune
modification persistante du niveau de journalisation n’existe.

### Nouvelle validation de la modification de journalisation le 2026-12-04

La suite a été relancée le 2026-12-04 UTC avec CPython 3.13.17 et les versions épinglées
`mcp 2.3.0`. `httpx2` a été résolu en **2.16.2** plutôt qu’en la version épinglée
**2.17.0**: l’index de paquets accessible s’arrêtait à la version 2.16.2 et l’hôte du fichier PyPI
a échoué lors de la négociation TLS depuis cette machine. `mcp 2.3.0` ne nécessite que
`httpx2>=2.10.0`, mais la version exacte **2.17.0 épinglée n’est PAS VÉRIFIÉE** ici. Aucun indicateur de
contournement TLS ni installation globale n’ont été utilisés. Inspector n’a **pas** été relancé pour
cette modification de journalisation ; les éléments concernant Inspector ci-dessus sont antérieurs à celle-ci.

## Régression de la découverte en mode fixe

Le SDK 2.3.0 précharge une découverte synthétique pour `Client(mode="2026-07-28")`;
`session.discover()` et peut la renvoyer sans envoyer de requête. L’exemple et les tests de
protocole appellent désormais `send_discover("2026-07-28")`, valident la réponse brute
comme `DiscoverResult`, l’adoptent et vérifient `session.protocol_version`.

La nouvelle régression du point d’entrée de l’exemple échouait avec le client d’origine :
aucune requête de découverte n’était observée. Elle réussit avec le client corrigé grâce au routage réel du SDK. Les vérifications ciblées du protocole, de stdio et des documents ont renvoyé
Les vérifications ciblées du protocole, de stdio et des documents ont renvoyé
**24 réussis** (à ce moment-là, avec quatre avertissements de l’utilitaire de journalisation du SDK, depuis supprimés):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

La suite complète a été relancée avec le résultat indiqué ci-dessus. Les éléments antérieurs concernant Inspector
restent indépendants ; Inspector n’a pas été relancé pour cette correction du client Python.

## Éléments explicitement non vérifiés

- **PostgreSQL en direct/pgvector/RLS:** aucune base de données de test configurée et préremplie.
  `test_live_database.py` est explicitement ignoré sans `TEST_DATABASE_URL`.
  Les simulations et l’analyseur SQL ne sont pas considérés comme une preuve de RLS.
- **Foundry:** aucun point de terminaison actif, déploiement ni identifiant Azure ; ingestion réelle,
  autorisation du fournisseur, qualité de similarité, latence et comportement des quotas non vérifiés.
- **VS Code:** aucune interaction avec l’application de bureau ni aucun test d’interopérabilité avec une version hôte précise.
- **Conteneurs:** aucune exécution de la compilation Docker/ni validation de l’image de base/de la plateforme.
- **Cloud:** aucun déploiement Azure ni test de la passerelle du serveur d’autorisation HTTP/aucun test,
  basculement de la haute disponibilité PostgreSQL/ni réception par Application Insights, ni mesure des coûts cloud.
- **Charge/sauvegarde:** aucun test de performance à l’échelle de la production ni test de restauration d’une sauvegarde active/aucun test de restauration d’une sauvegarde active.

Il s’agit d’exercices d’acceptation externes assortis de prérequis clairs, et non de raisons
de laisser l’application MCP exécutable utiliser un ancien protocole. La
[leçon/carte des sources](../README.md) distingue l’implémentation du travail guidé de l’
opérateur.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->