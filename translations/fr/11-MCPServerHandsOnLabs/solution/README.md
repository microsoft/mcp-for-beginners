# Base de données de vente au détail et solution de recherche

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez **CPython 3.13.17**, **mcp 2.3.0** et, en option, **Inspector 2.17.0**.
Il s’agit de l’application exécutable partagée pour
[les 13 ateliers du module 11](../README.md). Commencez par
[l’introduction](../00-Introduction/README.md), puis utilisez ce guide pour la configuration.
Chaque atelier dure de 45 à 90 minutes, sans compter la configuration, les téléchargements et le provisionnement.

## Ce que vous allez créer

L’application expose des outils en lecture seule pour l’état de santé, le schéma, les résumés des ventes, la recherche sémantique/hybride
et les recommandations. Le serveur utilise le routeur officiel `MCPServer`.
Les clients effectuent explicitement la découverte avec `mode="2026-07-28"`. Si aucun magasin n’est sélectionné,
une requête à plusieurs allers-retours (MRTR) est utilisée : le serveur demande une entrée et le client
réessaie avec la réponse. Les tests inspectent les résultats terminés et ceux nécessitant une entrée
sur le transport stdio réel.

En production, l’application utilise PostgreSQL/pgvector et Azure OpenAI dans Microsoft Foundry.
Les tests ne remplacent que ces dépendances externes grâce à l’injection via le constructeur.
Il n’existe ni option de simulation en production, ni solution de repli utilisant de faux vecteurs, ni outil SQL arbitraire,
ni écouteur HTTP non authentifié.

## Exécuter sans services externes

À la racine du dépôt, dans PowerShell :

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Vérifiez que Python affiche `3.13.17`. Sur macOS/Linux, remplacez par
`.venv/bin/python` et utilisez la syntaxe de shell correspondante.

Les exigences de test incluent celles de l’environnement d’exécution. Toutes les versions directes de l’environnement
sont épinglées dans [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Les exigences de test
installent également un analyseur PostgreSQL pour vérifier la syntaxe SQL. Aucun compte cloud,
aucune base de données, aucun démon Docker, service payant ou hôte de bureau n’est requis.

Si `TEST_DATABASE_URL` est absent, un test de la base de données en direct est explicitement ignoré. Une
exécution hors ligne réussie ne comporte aucun test échoué ; le test ignoré ne vérifie pas RLS.
Les faux objets hors ligne sont du code réservé aux tests dans `tests/fakes.py` et
`tests/stdio_server.py` ; ne les lancez pas comme serveur de production.

## Configurer l’application réelle

Consultez [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Copiez-le localement si nécessaire, mais notez que
Python ne charge pas automatiquement `.env`. Fournissez les valeurs via votre shell
ou votre hôte. Ne validez jamais de chaînes de connexion ou de jetons renseignés.

| Paramètre | Signification |
| --- | --- |
| `DATABASE_URL` | DSN PostgreSQL asyncpg restreint et protégé par mot de passe ; ne sert pas à provisionner ni à se connecter en superutilisateur |
| `ALLOWED_STORES` | Identifiants de magasin séparés par des virgules, sélectionnés par l’opérateur local de confiance, par exemple `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Facultatif jusqu’à la recherche/l’ingestion : point de terminaison de ressource HTTPS sans chemin de projet |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Nom réel de votre déploiement d’embedding compatible |
| `EMBEDDING_DIMENSIONS` | `1536`, conforme au schéma et à l’adaptateur |
| `INGEST_DATABASE_URL` | DSN d’ingestion réservé à l’opérateur ; ne doit jamais être fourni à un hôte MCP |
| `TEST_DATABASE_URL` | Base de données jetable préremplie avec données d’exemple, sur opt-in et utilisant le compte d’exécution restreint |

Il s’agit d’une **limite de confiance stdio locale**. N’acceptez pas `ALLOWED_STORES` de la part
des appelants d’outils, des métadonnées client ou d’en-têtes HTTP non vérifiés. Pour un service distant/multi-utilisateur,
complétez [la conception d’autorisation supplémentaire](../02-Security/README.md)
avant d’exposer un écouteur.

## Provisionner PostgreSQL

Utilisez une nouvelle base de données dédiée et jetable, avec pgvector disponible et une configuration appropriée
de mot de passe/TLS/réseau. En tant qu’opérateur de provisionnement, appliquez
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) une fois, puis [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Suivez [l’atelier sur la base de données](../04-Database/README.md) pour les étapes relatives aux rôles et aux mots de passe.

Le schéma crée un rôle `mcp_reader` avec accès SELECT uniquement et active RLS de force sur toutes les
tables des locataires. Accordez à l’application un compte distinct, non propriétaire, héritant de ce rôle. Ne lui
accordez jamais les privilèges de superutilisateur, `BYPASSRLS`, d’écriture ou de création de schémas arbitraires.
Le démarrage refuse les rôles manifestement capables de contourner les contrôles ; les droits et la propriété de la base de données doivent tout de même
être examinés par l’opérateur et vérifiés en conditions réelles.

Les données d’exemple sont synthétiques et les totaux connus : le chiffre d’affaires des vestes de pluie à Seattle est de
`"160.00"` pour deux unités ; celui des gants de jardinage à Redmond est de `"36.00"` pour trois unités.
Le script d’initialisation ne fabrique aucun embedding.

## Exécuter avec les dépendances réelles

Après avoir fourni `DATABASE_URL` et `ALLOWED_STORES=seattle`, exécutez :

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Saisissez le DSN complet de l’environnement d’exécution à l’invite masquée, par exemple
`postgresql://zava_app:<password>@<host>:5432/zava_lab` avec votre mot de passe
et votre hôte réels. Encodez les caractères réservés du mot de passe en pourcentage, comme
l’exigent les URI de connexion PostgreSQL. Ne collez pas d’identifiants dans un fichier suivi
par le contrôle de version ou dans un ticket.
La variable d’environnement qui en résulte est lisible par ce processus et ses
processus enfants ; utilisez un terminal de confiance et effacez-la lorsque vous avez terminé avec
`Remove-Item Env:DATABASE_URL`.

Le client utilise Python de cet environnement pour lancer `server.py`, effectue explicitement
la découverte et demande le rapport des ventes de Seattle. La commande d’hôte pour le
serveur lui-même est `python server.py` avec cet environnement virtuel.
Il attend des entrées MCP sur stdio ; ce n’est pas une URL de navigateur.

Seules la recherche et l’ingestion nécessitent une configuration Foundry. Suivez
[l’atelier sur la recherche](../07-Semantic-Search/README.md) pour accorder l’accès à l’identité du fournisseur distincte,
générer de vrais vecteurs avec `python ingest.py` et comparer
les résultats de recherche sémantique/hybride et de recommandation. Tout changement de modèle nécessite une
nouvelle ingestion compatible plutôt que le mélange d’espaces vectoriels.

## Vérifier l’isolation réelle de PostgreSQL

Définissez `TEST_DATABASE_URL` sur le compte d’exécution restreint de la base de données
dédiée déjà préremplie. Exécutez ensuite depuis `solution` :

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Définissez d’abord `DATABASE_URL` à l’aide de l’invite masquée ci-dessus. Le test en direct nécessite
l’autorisation d’accéder aux deux magasins préremplis ; utilisez donc le compte de base de données restreint
de l’atelier 04, et non un compte de provisionnement. Effacez les deux variables d’environnement lorsque
vous aurez terminé les exercices en direct.

Le test ne provisionne ni ne supprime de bases de données, ne crée pas de rôles et ne déploie rien.
Il vérifie le refus RLS réel en l’absence de contexte, l’accès aux deux magasins sur une connexion réutilisée,
les opérations concurrentes, le nettoyage après annulation et le refus des écritures. Sans le DSN,
pytest ignore ces vérifications ; les mocks ne permettent pas d’établir le comportement réel de RLS.

## Ce que vous avez appris

Une application cohérente peut enseigner le routage de protocole, l’accès sécurisé à la base de données, la recherche
et les limites opérationnelles sans dupliquer des extraits incomplets.
Revenez à la [carte des leçons](../README.md) ou commencez par
[l’introduction](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->