# Labo 4 : Automatiser un workflow GitHub et VS Code

Créez des outils MCP qui clonent un dépôt GitHub explicitement autorisé et ouvrent
le dossier obtenu dans VS Code avec le SDK MCP **2.3.0**.
Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Niveau :** Intermédiaire. **Durée :** 45–90 minutes, hors installation, téléchargements,
et provisionnement cloud.

## Objectifs pédagogiques

- Distinguer l'intention du modèle de l'autorisation de l'opérateur.
- Limiter l'accès au système de fichiers et aux processus avant d'ajouter des outils à un agent.
- Renvoyer des résultats typés et des erreurs d'exécution explicites.
- Tester les outils ayant des effets de bord via de véritables routes MCP avec des fixtures isolées.
- Distinguer le code pédagogique local d'un service de production authentifié.

## Prérequis

Terminez [TP 1 à 3](../README.md#learning-path). Installez CPython **3.13.17**
et Git. Le lancement effectif de l’éditeur nécessite également VS Code ou VS Code
Insiders et l’approbation explicite de l’opérateur. Le débogage utilise debugpy en option
**1.8.22** et [Inspector **2.18.0**](../inspector/README.md).
Aucun abonnement à un modèle n’est nécessaire pour les tests.

## Concevoir les outils

Lisez [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Il fournit
`git_clone_repo` et `open_in_vscode` ; l'outil météo copié a été supprimé.
Les outils renvoient des modèles Pydantic afin que les clients reçoivent une sortie lisible par machine.

L'opérateur (la personne qui exécute le serveur) configure un
`MCP_WORKSPACE` existant dédié. Une liste d'autorisation est un ensemble explicite de valeurs autorisées.
Chaque dossier demandé doit être résolu strictement à l'intérieur de celui-ci. Le clonage nécessite en outre
une URL HTTPS GitHub exacte dans `MCP_ALLOWED_REPOSITORIES`.
Les destinations existantes sont rejetées. Le processus Git n'effectue pas de récursion dans les sous-modules
et dispose d'un délai maximal borné. Aucun shell n'est utilisé.

L'ouverture d'un projet est un effet de bord distinct. Exigez `MCP_ALLOW_EDITOR=1`
et un exécutable natif de confiance dans `MCP_VSCODE_EXE` ou
`MCP_VSCODE_INSIDERS_EXE`. Les outils ne transforment pas un chemin fourni par le modèle en
commande shell et ne s'appuient pas sur les associations de fichiers Windows.

Une annotation telle que `destructiveHint: false` est une métadonnée descriptive, pas
une autorisation. Un déploiement authentifié nécessite également des autorisations par utilisateur
et un processus de confirmation avant de cloner ou de lancer un éditeur.

## Exécuter l'exemple

Suivez les [instructions exactes de configuration et les commandes de l'exemple](code/github_mcp_server/README.md).
Par défaut, la découverte fonctionne, mais les deux outils refusent les effets de bord. Conservez cette
configuration par défaut pendant que vous explorez les schémas et les résultats d'erreur dans Inspector.
Essayez `git_clone_repo` avec une URL HTTPS GitHub et un nouveau dossier relatif
sans configurer de liste d'autorisation. Attendez-vous à une erreur indiquant que le dépôt ne figure pas
dans `MCP_ALLOWED_REPOSITORIES` ; aucun clonage ne devrait démarrer.

Pour Agent Builder de bureau ou le mode agent de Copilot, ajoutez manuellement le point de terminaison
HTTP Streamable local, ou configurez le processus stdio. Utilisez uniquement une version hôte
prenant en charge le protocole cible et n'autorisez que les outils prévus.
Choisissez un modèle disponible dans votre compte ; ne dépendez pas d'un nom de modèle provenant
de l'ancien atelier.

Une fois que l'opérateur a configuré l'espace de travail, la liste d'autorisation des dépôts et l'éditeur,
voici un exemple de requête :

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Les requêtes destinées aux outils ne remplacent pas la confirmation imposée par l'hôte. Ne fournissez pas
d'identifiants et n'exécutez pas cette requête sur un dépôt réel pendant la validation
automatisée.

## Tester sans mutations externes

Depuis l'[environnement de validation à la racine du module](../README.md#install-and-test-the-complete-module) :

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Le test Git crée et clone un dépôt local temporaire. Il remplace uniquement
la source GitHub distante ; le comportement réel de Git et du système de fichiers s'exécute donc dans
la fixture. Le test de l'éditeur capture l'invocation exacte du processus natif
sans ouvrir d'application. Les cas de destination répétée, d'URL invalide, de sortie du chemin,
d'autorisation et de délai d'attente renvoient des erreurs explicites via MCP.

Ces tests ne prouvent pas qu'un véritable clonage GitHub ou une interface graphique de bureau fonctionne. N'effectuez de telles
vérifications qu'avec une autorisation distincte, dans un répertoire dédié. Consultez la
[limite de production](../README.md#connect-and-deploy-safely) avant de déployer
tout service lançant des processus.

## Vérifier et dépanner

Pourquoi l'exemple de requête ne constitue-t-il pas une autorisation suffisante ? Le modèle peut demander
un outil, mais le serveur impose l'espace de travail, la liste d'autorisation des URL et le paramètre
de l'éditeur ; un hôte de production nécessite également une confirmation propre à l'utilisateur. Si un appel
est refusé après approbation, vérifiez l'URL exacte, l'espace de travail existant et le
dossier relatif à l'aide des [instructions de l'exemple](code/github_mcp_server/README.md#troubleshooting).

## Résultats de l'atelier

Vous avez pratiqué la sélection de modèles, la découverte moderne d'outils, l'automatisation du navigateur,
les fonctionnalités météo typées et les outils de workflow tenant compte des autorisations.
Précédent : [Labo 3 : Créer et déboguer un serveur météo](../lab3/README.md).
Passez au
[Module 11](../../11-MCPServerHandsOnLabs/README.md), ou consultez de nouveau la
[présentation du Module 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->