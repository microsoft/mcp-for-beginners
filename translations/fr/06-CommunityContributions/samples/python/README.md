# Exemple de contribution CSV locale

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** intermédiaire. **Durée estimée :** 45–90 minutes, hors configuration et
téléchargement des dépendances.

Ce serveur créé pour le programme pédagogique utilise le SDK Python officiel pour illustrer
une contribution utile sans base de données, modèle, clé API ni service réseau.
Il utilise `mcp==2.3.0` et CPython `3.13.17`. La version minimale de Python du SDK
est 3.10 ; les autres environnements d’exécution n’ont pas été entièrement validés pour cet exemple.

## Ce que vous allez faire

Exécutez un client qui démarre un serveur local, découvre son outil et lui demande de
résumer, filtrer et convertir du texte CSV (valeurs séparées par des virgules). Modifiez ensuite
le filtre du client et prévoyez le résultat. Vous aurez besoin de notions de base en Python, JSON,
terminal et appels d’outils MCP issues de la
[leçon communautaire](../../README.md).

Vous aurez besoin d’une copie locale de ce dépôt, de CPython `3.13.17`, d’un terminal
et d’un accès réseau pour installer les paquets épinglés. Aucun compte ni aucune clé API n’est
nécessaire. Utilisez des données synthétiques : ne mettez pas de données CSV personnelles ou confidentielles dans
le code d’exemple, les problèmes publics ou les journaux.

## Configuration et exécution

Depuis la racine du dépôt, accédez au répertoire de l’exemple et créez un environnement Python
isolé. L’installation des paquets nécessite un accès réseau ; l’exécution de
l’exemple n’en nécessite pas.

Sous Windows PowerShell, avec la version de CPython sélectionnée dans `PATH` :

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

Sous macOS ou Linux :

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Vérifiez la sortie de la commande de version avant de continuer. Les tests et le client ont été exécutés sous
Linux avec CPython `3.13.17`. Les étapes exactes pour créer un environnement virtuel vierge et
CPython `3.13.17` sous macOS et Windows sont **NON VÉRIFIÉS**, car elles n’ont
pas été exécutées. Sous Windows avec CPython `3.13.14`, des délais d’attente intermittents lors de la découverte et
de l’arrêt se sont produits ; ils n’indiquent pas nécessairement une erreur de configuration.
Pour une utilisation à l’exécution uniquement, installez plutôt `requirements.txt` ; la commande de test
nécessite `requirements-test.txt`.

Le client lance `csv_server.py` avec le même interpréteur, envoie une véritable
`server/discover`, vérifie et adopte son résultat, répertorie l’outil et appelle les
trois opérations. Il épingle la révision moderne ; il ne se rabat pas sur une
poignée de main d’initialisation héritée. Les échecs sont propagés au lieu d’être affichés
comme des résultats réussis. Le serveur écrit les messages du protocole uniquement sur stdout ;
les diagnostics du SDK sont envoyés sur stderr.

La sortie JSON comprend `protocol: "2026-07-28"`, un outil nommé
`csv_processor`, un résumé avec `rowCount: 2`, un filtre qui renvoie Grace à
New York et deux enregistrements convertis. `supported_versions` est la liste réellement
annoncée par le serveur, et non une attente codée en dur selon laquelle il ne prend en charge
qu’une seule révision.

## Essayez un autre filtre

1. Ouvrez `client.py` dans un éditeur de texte. Recherchez `filter_value="York"` et remplacez
   `York` par `London`. Enregistrez le fichier.
2. Depuis le répertoire de l’exemple, relancez le client avec le même interpréteur :
   `.\.venv\Scripts\python.exe client.py` dans PowerShell, ou
   `.venv/bin/python client.py` sous macOS/Linux.
3. Dans `results.filter`, attendez-vous à ce que `filteredRowCount` soit égal à `1` et que `data`
   contienne Ada à Londres au lieu de Grace à New York. Le résumé et la
   conversion contiennent toujours les deux enregistrements.
4. Remplacez `London` par `York` et enregistrez. Relancez le client et les tests pour
   rétablir et vérifier l’exemple d’origine.

Pourquoi le filtre a-t-il trouvé Londres ? Il vérifie si la valeur du filtre apparaît
sous forme de sous-chaîne littérale respectant la casse dans le champ `city`.

## Dépannage

- **La version de Python diffère ou la commande est introuvable :** installez CPython
  `3.13.17` et assurez-vous que l’interpréteur associé à cette version figure dans le chemin d’accès de votre terminal.
  Recréez l’environnement virtuel avec cet interpréteur.
- **L’installation du paquet échoue :** vérifiez l’accès réseau et relancez la commande
  d’installation depuis ce répertoire. Les dépendances des tests installent également le SDK.
- **`No module named mcp` ou `pytest` :** utilisez le Python de l’environnement virtuel
  indiqué ci-dessus et installez `requirements-test.txt` dans cet environnement.
- **`server/discover` expire :** vérifiez que l’environnement virtuel utilise la
  version de Python et les dépendances documentées, puis réessayez. Le client attend
  dix secondes une réponse ; le démarrage lent d’un serveur peut dépasser cette limite.
- **Erreur concernant les en-têtes CSV ou la largeur des lignes :** fournissez des en-têtes uniques et non vides
  ainsi que le même nombre de champs dans chaque ligne. Consultez les limites ci-dessous.
- **Le client ou les tests échouent après l’expérience avec le filtre :** rétablissez `York` dans
  `client.py` ; le test du client documenté attend l’exemple d’origine.

## Contrat de l’outil

Tous les appels nécessitent `csv_data` (texte CSV) et `operation`.

| Opération | Arguments supplémentaires | Résultat structuré |
| --- | --- | --- |
| `summary` | Aucun | Colonnes, nombres et cinq premières lignes d’exemple |
| `filter` | `filter_column`, `filter_value` | Nombres et enregistrements correspondants |
| `convert` | Aucun | `columns`, `rowCount`, toutes les lignes dans `data` |

Les champs du résumé sont `columns`, `columnCount`, `rowCount` et `sampleRows`.
Les champs du filtre sont `originalRowCount`, `filteredRowCount` et `data`.

Le filtrage utilise une correspondance de **sous-chaîne littérale** respectant la casse, et non une
expression régulière. Une valeur de filtre vide correspond à toutes les lignes. Les arguments de filtre pour
une autre opération sont des erreurs. La conversion conserve les valeurs sous forme de chaînes,
y compris les identifiants tels que `"001"`. Un CSV ne contenant que des en-têtes est valide et renvoie
aucune ligne de données.

Le serveur accepte au maximum 16 384 octets UTF-8, 100 lignes de données et 32 colonnes.
Les en-têtes doivent être non vides et uniques, et chaque enregistrement doit avoir la même largeur
que les en-têtes. Les virgules et les sauts de ligne entre guillemets sont pris en charge. Les lignes vides sans champ
sont rejetées car leur largeur ne correspond pas. Les entrées manquantes, les opérations non prises en charge,
les CSV mal formés et le dépassement des limites produisent des résultats d’outil indiquant l’erreur.

Le serveur n’accepte pas les URL, n’ouvre pas de fichiers, n’évalue pas les formules et ne déduit pas les
types de données numériques. La conversion renvoie des enregistrements compatibles avec JSON ; elle
n’exporte pas de feuille de calcul. Ce sont des limites au niveau de l’application, et non des limites de taille de message
ou de débit au niveau du transport. Un hôte doit tout de même limiter les messages entrants,
la concurrence et les ressources totales des processus. Cet exercice local ne
montre pas le déploiement HTTP distant, l’authentification, la publication dans un registre
ni l’intégration à l’interface utilisateur de l’hôte.

## Tests

`python -m pytest -q` teste le SDK officiel installé avec de véritables entrées/sorties standard de sous-processus,
et non un transport simulé. Il couvre la découverte, le schéma d’entrée généré,
les trois opérations, le filtrage littéral, les champs entre guillemets, la conservation des valeurs
sous forme de chaînes, les résultats vides, les entrées mal formées, les limites exactes et leurs
dépassements, ainsi que le client documenté. Un test sur le protocole brut vérifie les
métadonnées modernes, les enveloppes complètes des résultats et le rejet des versions non prises en charge
sans envoyer `initialize`.

Il n’y a pas d’étape de compilation ou de génération pour ces fichiers source Python. L’installation,
les imports, les tests et l’exécution du client de bout en bout sont les vérifications exécutables pertinentes ;
il ne s’agit pas de la génération d’une distribution empaquetée.

## Références

Le comportement CSV est du code pédagogique, et non une bibliothèque standard intégrée à MCP.
Pour découvrir les API du SDK utilisées ici, consultez :

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md) :
  `MCPServer`, `@mcp.tool()`, schémas dérivés des types et nom officiel du paquet.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py) :
  enregistrement des outils et service stdio.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py) :
  `ToolError` pour les erreurs d’application visibles.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py) :
  mode client épinglé et résultats typés de découverte, de liste et d’appel.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py) :
  `send_discover` et `adopt`.

Référence du protocole :
[Gestion des versions et compatibilité MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Points clés à retenir

Le client découvre un outil local et l’appelle avec du texte CSV. Le serveur
renvoie des résultats structurés, conserve les chaînes et rejette les entrées non valides.

## Étape suivante

Revenez à la [leçon communautaire](../../README.md), ou poursuivez avec
[Leçons des premiers utilisateurs](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->