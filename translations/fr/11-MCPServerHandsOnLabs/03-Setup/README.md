# Configuration de l’environnement

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez CPython **3.13.17**, **mcp 2.3.0**, et l’Inspector facultatif **2.18.0**.
Le [configuration de la solution](../solution/README.md) constitue le guide de référence faisant autorité.
Prévoyez 45 à 90 minutes pour le laboratoire, sans compter les téléchargements et le provisionnement du cloud.
Lisez [les consignes de sécurité](../02-Security/README.md) d’abord et munissez-vous de Python, Git et d’un
éditeur à disposition. Une base de données et Azure sont facultatifs pour l’exercice hors ligne.

## Objectifs d’apprentissage

- Installer et configurer les outils de développement.
- Provisionner les ressources Azure nécessaires aux exercices facultatifs avec un fournisseur.
- Configurer PostgreSQL et des conteneurs facultatifs.
- Valider la connectivité avant d’utiliser MCP.
- Résoudre les problèmes de configuration et de dépendances.
- Comprendre la structure des fichiers et le flux de développement.

## Commencer hors ligne

Installez la version de CPython prise en charge depuis
[les téléchargements Python](https://www.python.org/downloads/release/python-31317/).
Utilisez Git et un éditeur. Depuis la racine du dépôt dans PowerShell :

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Vérifiez que l’interpréteur indique `3.13.17`. La suite hors ligne utilise des dépendances externes
réservées aux tests avec le SDK MCP réel. Elle n’a pas besoin d’identifiants de base de données/cloud.
L’absence de test RLS en direct, explicitement indiqué comme ignoré, est attendue sans
`TEST_DATABASE_URL` ; ce n’est pas une validation de RLS.

Sur macOS/Linux, utilisez les mêmes commandes avec `.venv/bin/python` à la place du
chemin de l’exécutable Windows, ainsi que la syntaxe de répertoire/environnement de votre shell.
Ne désactivez pas la vérification des certificats pour résoudre un problème de téléchargement de paquet.

## Configurer une vraie base de données

Utilisez une base de données PostgreSQL **dédiée et jetable** avec pgvector installé.
La disponibilité des versions de PostgreSQL et pgvector varie selon le fournisseur et
l’installation. Utilisez le
[laboratoire de base de données](../04-Database/README.md) pour créer le schéma, y insérer des données et
créer un identifiant de connexion restreint. La sécurité de la couche transport (TLS) protège le trafic réseau
entre l’application et le service de base de données.

Copiez `.env.example` vers `.env` pour vous en servir comme référence de configuration. Python
ne charge pas automatiquement ce fichier. Fournissez les valeurs via le shell ou le mécanisme
d’environnement/de secrets de votre hôte. `.env` est ignoré par Git et exclu du
contexte de construction du conteneur. Une variable d’environnement est une valeur nommée fournie
à un processus ; un nom de source de données (DSN) est une chaîne de connexion identifiant la
base de données et l’identifiant de connexion.

Définissez `DATABASE_URL` sur le DSN de l’identifiant d’exécution restreint, et définissez
`ALLOWED_STORES=seattle` dans la configuration de processus approuvée. Ne mettez pas de mots de passe
dans l’historique des commandes ni dans un fichier suivi par Git. Dans VS Code, utilisez la
configuration basée sur une invite dans le [laboratoire 09](../09-VS-Code/README.md).

## Ajouter Microsoft Foundry uniquement si nécessaire

Les outils de vente/schéma/état de santé n’ont pas besoin d’un déploiement d’incorporation. La recherche et
l’ingestion en ont besoin. En suivant le processus de provisionnement approuvé par votre organisation :

1. Sélectionnez l’abonnement Azure, la région, le groupe de ressources et le budget prévus.
1. Provisionnez une ressource Azure OpenAI dans Microsoft Foundry et déployez un
   modèle d’incorporation prenant en charge les 1536 dimensions demandées par l’exemple.
1. Accordez à l’identité d’exécution/d’ingestion le privilège minimal nécessaire, tel que
   `Cognitive Services OpenAI User`, limité à cette ressource.
1. Définissez `AZURE_OPENAI_ENDPOINT` sur le point de terminaison de la ressource et
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` sur **le nom de votre déploiement**.
1. Connectez-vous localement avec votre identité Azure CLI approuvée, ou utilisez une identité
   managée dans un environnement Azure approuvé.

Le point de terminaison de la ressource n’est pas une URL de projet Foundry. Ne devinez pas le nom
d’un déploiement de modèle, sa disponibilité, ses limites de jetons ni son coût à partir d’un exemple.
Suivez [le guide actuel sur les incorporations](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Le provisionnement cloud et les appels facturables sont des exercices facultatifs, et ne font pas partie
de la commande de test par défaut.

## Flux de travail facultatif avec conteneurs

Utilisez [le Dockerfile fourni](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) comme exercice de
conditionnement local stdio. Lisez [les contraintes de déploiement](../10-Deployment/README.md)
avant de l’exécuter. L’installation de Docker, l’activation de la virtualisation ou le déploiement
d’une infrastructure cloud ne sont pas nécessaires pour le parcours hors ligne.

## Résoudre les problèmes couche par couche

| Symptôme | Vérification |
| --- | --- |
| Erreur d’importation du SDK | Vérifiez l’interpréteur sélectionné et `mcp==2.3.0` dans cet environnement. |
| Variable d’environnement manquante | Fournissez `DATABASE_URL` et `ALLOWED_STORES` de manière approuvée ; n’ajoutez pas de valeurs par défaut trop permissives. |
| Échec de l’accès à la base de données | Vérifiez séparément le mot de passe, TLS, le routage réseau, l’appartenance aux rôles, le schéma et l’installation de pgvector. |
| Rapport vide | Vérifiez les données de test synthétiques, les dates et le magasin autorisé. Ne désactivez pas RLS. |
| Erreur fournisseur 401/403 | Vérifiez l’audience du jeton du fournisseur et le rôle de l’identité limité à la ressource. |
| Erreur fournisseur 404 | Vérifiez le point de terminaison de la ressource et le nom réel du déploiement. |
| Erreur de dimension du vecteur | Faites correspondre le schéma, l’ingestion, les vecteurs de requête et la configuration du déploiement. Réingérez après un changement de modèle. |
| L’hôte utilise un ancien protocole | Mettez l’hôte à jour ou utilisez le client officiel ; ne rétablissez pas une poignée de main dans cet exemple. |

## Exercice

Exécutez le parcours hors ligne dans un nouvel environnement virtuel. Notez l’interpréteur,
la version du SDK, le résultat de la commande et les tests explicitement ignorés. Choisissez ensuite
si vous souhaitez provisionner des services externes ; séparez ces résultats des éléments de preuve hors ligne.

Vérifiez votre résultat : pytest devrait se terminer sans échec. Sans
`TEST_DATABASE_URL`, le test de base de données en direct est ignoré ; cela ne prouve pas
que l’isolation PostgreSQL fonctionne.

## Ce que vous avez appris

Une configuration utile commence par une vérification locale reproductible, et non par un déploiement cloud.
[Précédent : sécurité](../02-Security/README.md) |
[Suivant : conception de la base de données](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->