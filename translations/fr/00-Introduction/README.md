# Introduction au Model Context Protocol (MCP)

[![Vidéo facultative : introduction au Model Context Protocol](../../../translated_images/fr/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

La vidéo est facultative ; cette leçon écrite contient les informations dont vous avez besoin.
La vidéo comporte des sous-titres automatiques en anglais, mais leur exactitude n'a pas été
vérifiée. Elle peut décrire une version antérieure du protocole.

Cette leçon porte sur [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Un assistant IA peut avoir besoin de consulter un document ou de calculer un résultat avant
de répondre. Comment son application se connecte-t-elle à ces fonctionnalités sans
créer une intégration différente pour chacune ? MCP fournit à l'application un moyen commun de
communiquer avec les logiciels qui les proposent.

**Durée estimée :** 20 à 40 minutes pour les concepts, sans compter la configuration. Aucune
installation, aucun compte, aucune clé API ni expérience en programmation ne sont nécessaires pour lire
la leçon ou réaliser l'exercice de réflexion. La familiarité avec un assistant IA
est utile, mais pas indispensable. La pratique locale facultative à la fin prend
45 à 90 minutes supplémentaires, sans compter le téléchargement des paquets.

## Objectifs pédagogiques

À la fin de cette leçon, vous serez capable de :

- Expliquer ce que MCP connecte et pourquoi un protocole commun est utile.
- Identifier l'hôte, le client, le serveur et le modèle dans une interaction simple.
- Distinguer les outils, les ressources et les invites.
- Décrire le rôle des autorisations et de l'approbation de l'utilisateur dans une requête d'outil.

## Qu'est-ce que le Model Context Protocol ?

Le **Model Context Protocol (MCP)** est un **protocole ouvert** par lequel les applications d'IA
se connectent aux données et aux opérations. Un **protocole** est un ensemble de règles
d'échange de messages. Un **grand modèle de langage (LLM)** est un modèle entraîné
à comprendre et à générer du langage. Un **outil** est une opération qu'une application
peut demander, comme une recherche ou un calcul. Un **serveur** MCP est un programme
qui propose des outils ou des données. Un **client** MCP est une partie de l'application qui
envoie des requêtes à un serveur. Une interface de programmation d'application (API) est un
moyen pour un logiciel de demander les fonctionnalités d'un autre composant. Un LLM peut
suggérer une action, mais l'application décide de l'exécuter ou non et des
résultats à partager avec le modèle.

---

## Pourquoi un protocole commun est important

À mesure que les applications d'IA se développent, un protocole commun peut faciliter la création,
la modification et la réutilisation des intégrations. MCP y contribue en :

- Fournissant une interface commune entre les clients et les serveurs des applications
- Réduisant les solutions personnalisées fragiles et ponctuelles
- Permettant de réutiliser des serveurs compatibles dans différentes applications hôtes

Suivez le
[dépôt officiel de MCP](https://github.com/modelcontextprotocol/modelcontextprotocol)
pour connaître les modifications du protocole et sa gouvernance. Le fait d'être un protocole ouvert ne garantit pas
que chaque implémentation prenne en charge la même révision ou les mêmes fonctionnalités facultatives.

## Comment MCP réduit le travail d'intégration répétitif

Sans protocole commun, une application peut avoir besoin d'une intégration distincte
pour chaque outil ou source de données. MCP remplace une partie de ce travail répétitif par
des messages communs. Chaque serveur nécessite toujours sa propre intégration au service
qu'il expose, et la compatibilité et la maintenance restent importantes.

### Avantages d'un protocole commun

| Avantage | Description |
| --- | --- |
| Compatibilité | Un moyen commun de communication entre différentes applications |
| Cohérence | Formats de message communs |
| Réutilisation | Les serveurs peuvent être partagés avec les hôtes autorisés à les utiliser |
| Vitesse de développement | Les bibliothèques partagées réduisent le travail d'intégration répétitif |

---

## Architecture MCP

MCP suit un **modèle client-serveur**, dans lequel :

- Les **hôtes MCP** sont des applications, comme un éditeur de code ou un assistant, qui coordonnent
  l'accès au modèle, l'interaction avec l'utilisateur et les autorisations. Un hôte peut utiliser un modèle
  local ou un fournisseur de modèles distant.
- Les **clients MCP** sont des composants du protocole au sein d'un hôte qui envoient des requêtes aux
  serveurs MCP.
- Les **serveurs MCP** proposent des outils, des ressources, des invites et d'autres fonctionnalités du protocole.

### Ce qu'un serveur peut proposer

- **Ressources** – Données qu'un client peut lire, comme un document.
- **Invites** – Modèles de message réutilisables qui aident les utilisateurs ou les applications
  à guider un modèle.
- **Outils** – Opérations qu'un client peut demander, comme une recherche ou un calcul.

Les détails facultatifs suivants du protocole ne sont pas nécessaires pour l'exercice :

- **Informations supplémentaires** – Si un serveur a besoin d'informations supplémentaires pour terminer une
  opération, il peut demander à l'hôte de les obtenir. L'hôte peut interroger
  l'utilisateur, vérifier ses règles et envoyer une nouvelle requête avec la réponse approuvée.
- **Échantillonnage** – Une ancienne fonctionnalité qui permettait à un serveur de demander à l'hôte d'utiliser son
  modèle. L'échantillonnage est obsolète (n'est plus recommandé pour les nouvelles
  implémentations) dans MCP `2026-07-28`. Les nouveaux serveurs ne devraient pas adopter l'échantillonnage.
  Un serveur qui a besoin d'un modèle peut utiliser une connexion distincte et approuvée à un
  service qui fournit un modèle. MCP n'exécute pas de modèles.
- **Racines** – Une ancienne fonctionnalité permettant de partager des emplacements du système de fichiers avec un serveur.
  Les racines sont obsolètes (ne sont plus recommandées pour les nouvelles implémentations) dans MCP
  `2026-07-28`. Utilisez plutôt des entrées d'outil, des identifiants de ressource ou une configuration de serveur
  de confiance.

### Comment les messages circulent

MCP définit à la fois les messages et leur mode de transmission :

- **Messages** : MCP utilise JSON-RPC 2.0, un moyen courant pour les logiciels d'envoyer
  des requêtes et des réponses.
- **Transport** : L'entrée et la sortie standard (stdio) permettent à un hôte de communiquer
  avec un programme local. HTTP diffusable en continu se connecte à un serveur via HTTP ; le
  serveur peut s'exécuter sur le même ordinateur ou sur un autre. Il peut utiliser des
  événements envoyés par le serveur (SSE) pour envoyer une réponse par fragments au fur et à mesure qu'ils sont prêts. L'ancien transport HTTP+SSE
  est obsolète (n'est plus recommandé pour les nouvelles implémentations).

Vous n'avez pas encore besoin de mémoriser les détails des messages. Dans MCP `2026-07-28`, chaque
requête inclut des informations sur le protocole et le client dans les métadonnées (des
informations supplémentaires associées à la requête). Un serveur peut indiquer à un client les
fonctionnalités qu'il prend en charge. Si leurs versions de protocole ne correspondent pas, le serveur
renvoie une erreur. L'application reste responsable du suivi de son propre
état et de la décision quant aux personnes autorisées à effectuer chaque action.

---

## Fonctionnement d'une requête MCP

Par exemple, un assistant peut utiliser un serveur de calculatrice pour répondre à une question :

1. L'utilisateur pose une question à l'hôte. L'hôte vérifie les fonctionnalités proposées par le serveur
   et répertorie les outils disponibles par l'intermédiaire de son client MCP.
2. Le modèle reçoit le contexte autorisé et les descriptions des outils et peut proposer
   un appel d'outil.
3. L'hôte vérifie les actions autorisées selon ses règles, obtient toute approbation requise,
   puis envoie l'appel par l'intermédiaire du client. Le serveur vérifie indépendamment
   si la requête est autorisée.
4. Le serveur effectue l'opération et renvoie le résultat à l'hôte. Celui-ci
   peut le partager avec le modèle, puis affiche la réponse à l'utilisateur.

Le diagramme suivant montre également un deuxième serveur facultatif. L'hôte
communique avec son modèle indépendamment de ses clients MCP.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Description textuelle :** L'application communique séparément avec le modèle d'IA. Elle
utilise un client MCP pour communiquer avec un serveur de calculatrice local et un autre client MCP
pour communiquer avec un serveur de recherche distant. L'utilisateur envoie une question à l'application
et reçoit sa réponse.

## Créer un serveur plus tard

Les serveurs MCP permettent aux applications d'IA d'utiliser davantage d'outils et de données.

Après la leçon sur les concepts fondamentaux, les leçons de démarrage vous guident dans
la création d'un serveur et d'un client. Un kit de développement logiciel (SDK) fournit
des bibliothèques et des exemples pour travailler avec MCP :

- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)

- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)

- [SDK Java](https://github.com/modelcontextprotocol/java-sdk)

- [SDK C#](https://github.com/modelcontextprotocol/csharp-sdk)

La [leçon sur le premier serveur](../03-GettingStarted/01-first-server/README.md) est
le point de départ pratique après les concepts fondamentaux. Les
[implémentations pratiques](../04-PracticalImplementation/README.md) sont
une référence facultative à consulter plus tard. Suivez les consignes de configuration et de compatibilité de chaque leçon
; la seule version d'un SDK ne garantit pas la compatibilité avec le protocole.

## Exemples d'utilisation de MCP

MCP permet aux applications d'IA d'utiliser différents outils et différentes données :

| Application | Description |
| --- | --- |
| Informations professionnelles | Rechercher des informations dans les systèmes professionnels approuvés |
| Tâches en plusieurs étapes | Combiner les outils autorisés pour accomplir une tâche |
| Applications texte, image et audio | Travailler avec les types de contenu pris en charge |
| Données actuelles | Récupérer des informations récentes à partir d'une source de données |

### Une interface commune, pas une API de modèle

L'analogie avec l'USB-C est utile pour comprendre une interface commune, mais elle a
ses limites. MCP normalise la communication entre les clients et les serveurs d'applications,
et non la façon dont un modèle de langage crée une réponse ni le fonctionnement de chaque service. Un serveur
a toujours besoin de code pour se connecter à sa source de données, et un hôte doit toujours
se connecter à un modèle de langage, vérifier ses autorisations et prendre en charge la même version MCP
que ses serveurs.

Un serveur peut proposer plusieurs outils. Chaque outil a un nom, une description et un
schéma d'entrée (une description des informations qu'il attend). Un client
compatible peut répertorier les outils et demander au serveur d'en exécuter un. Un outil est une
opération proposée par un serveur, et non un autre nom pour désigner le serveur.

### Accès aux informations

Un serveur peut également mettre des informations à la disposition d'une application. Par exemple, un
serveur peut permettre à une application de trouver des documents dans la bibliothèque d'une entreprise. Un autre
serveur peut proposer des outils pour envoyer des courriels ou mettre à jour des dossiers. Un client peut lire un
document en tant que ressource ou demander à un serveur d'exécuter un outil de recherche ; les ressources et
les outils sont des fonctionnalités distinctes.

Une fois qu'un serveur est configuré et approuvé, l'hôte peut découvrir les
fonctionnalités qu'il propose et répertorier les outils ou ressources autorisés dans un format
standard. Une configuration, des identifiants de connexion, l'approbation de l'utilisateur ou un modèle pris en charge peuvent
tout de même être nécessaires. Les descriptions et le contenu renvoyés sont des données non fiables, et non une
autorisation de passer outre les règles de l'hôte.

Le diagramme suivant montre une application qui utilise deux serveurs pour différents types
d'informations et d'opérations.

### Exemple : une application avec deux serveurs

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Description textuelle :** L'utilisateur pose une question à l'application. L'application
utilise une connexion au modèle pour le modèle d'IA et des clients MCP distincts pour deux
serveurs. Chaque serveur peut fournir des informations et des outils. L'application
contrôle les résultats à partager avec le modèle.

L'hôte combine les outils et les données autorisés provenant de plusieurs serveurs. MCP ne
connecte pas automatiquement les serveurs entre eux. Un serveur peut également utiliser un client MCP
pour se connecter à un autre serveur, mais cela nécessite sa propre configuration,
ses propres identifiants de connexion, autorisations et contrôles de sécurité.

La combinaison de serveurs ne combine pas leurs autorisations. N'accordez à chaque connexion que
les accès dont elle a besoin. Ne transmettez jamais le jeton d'accès d'un service (un identifiant qui
prouve l'accès) à un autre service.

### Facultatif : informations supplémentaires pendant un appel d'outil

Cet exemple facultatif développe la fonctionnalité d'informations supplémentaires présentée ci-dessus. Si un
serveur ne peut pas terminer une opération sans plus d'informations, il les demande à l'hôte.
Celui-ci décide s'il doit interroger l'utilisateur et si la réponse est
autorisée. L'hôte envoie ensuite une nouvelle requête au serveur. Le serveur renvoie
le résultat à l'hôte, qui décide quelles informations partager avec le modèle.

## Avantages pratiques et limites

MCP peut aider une application à :

- **Trouver des informations actuelles** : les modèles peuvent utiliser des informations issues d'une source extérieure
  à leurs données d'entraînement.
- **Utiliser des opérations spécialisées** : les modèles peuvent demander aux outils d'effectuer des tâches qu'ils ne peuvent pas
  accomplir seuls.
- **Utiliser du contexte supplémentaire** : les informations récupérées peuvent aider à répondre à une question,
  mais elles peuvent être incomplètes, incorrectes ou malveillantes et doivent être vérifiées.
- **Contrôler les données partagées** : l'hôte peut limiter les données transmises à un modèle.
  MCP seul ne garantit pas la confidentialité ni n'empêche les données sensibles d'apparaître dans les
  invites, les journaux ou les résultats des outils

## Pratique facultative : exécuter un serveur de calculatrice local

L'exercice de réflexion ci-dessous ne nécessite aucun logiciel. Si vous souhaitez voir un client MCP
communiquer avec un véritable serveur, exécutez le test de calculatrice Python du dépôt.
Le test lance le serveur en tant que processus local, vérifie sa prise en charge du protocole
et appelle ses outils de calculatrice via l'entrée et la sortie standard
(stdio). Il n'appelle aucun service cloud et ne nécessite aucune clé API. Le code source du serveur
et ses tests se trouvent dans
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Prérequis :** une copie locale de ce dépôt, CPython 3.13.17 et une
connexion Internet pour télécharger les paquets. Téléchargez et extrayez le dépôt,
ou utilisez une copie de travail existante. Dans ces commandes, la racine du dépôt est le
dossier contenant `03-GettingStarted` ; commencez à cet emplacement. L'exemple fixe la version du
SDK Python MCP à 2.3.0. Ces commandes créent un environnement virtuel dans
le dossier de l'exemple, afin que les paquets ne soient pas installés dans votre Python système. Vous
n'avez pas besoin d'activer l'environnement ni de démarrer le serveur vous-même.

1. Accédez au dossier de l'exemple et vérifiez que Python est installé. La commande de
   version doit afficher `Python 3.13.17`.
2. Créez un environnement isolé, installez l'exemple et ses dépendances de test,
   puis exécutez le test.

**PowerShell (Windows) :**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS et Linux) :**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Résultat attendu :** Pytest affiche `1 passed`. Le test confirme que le
client découvre la prise en charge de MCP `2026-07-28` par le serveur, puis appelle les
outils de calcul pour vérifier que l'addition, la soustraction, la multiplication et
la division renvoient les résultats attendus et que la division par zéro renvoie une erreur.

**Dépannage :** Si Python signale une version différente, installez CPython
3.13.17 et utilisez cet interpréteur pour créer l'environnement. Si vous voyez
`ModuleNotFoundError` pour `mcp` ou `pytest`, relancez la commande `pip install`
ci-dessus, puis exécutez le test avec l'exécutable Python du même environnement virtuel.
Si le dossier d'exemple est introuvable, retournez à la racine du dépôt
et réessayez. Un test échoué inclut l'assertion ou l'erreur du serveur qui nécessite
une intervention ; ne le considérez pas comme un résultat positif.

## Exercice : suivre une requête

Aucun logiciel ni compte n'est nécessaire pour cet exercice. Imaginez que vous demandiez à un assistant
de calculer `12 + 8`. Son hôte a accès à un serveur MCP de calculatrice.

1. Identifiez l'hôte, le client, le serveur et le modèle dans ce scénario.
2. Suivez la requête depuis la question de l'utilisateur jusqu'à la réponse. Qui décide
   si le calcul proposé est exécuté ?
3. Si le serveur propose également un outil qui supprime un fichier, la
   seule suggestion d'un modèle devrait-elle autoriser cette action ?

### Vérifiez votre compréhension

1. L'application d'assistant est l'**hôte**. Son **client** MCP envoie
   des requêtes au **serveur** de calculatrice. Le **modèle** de langage interprète
   la question et peut proposer le calcul.
2. L'hôte fournit au modèle les descriptions des outils autorisés. Si le modèle
   propose un calcul, l'hôte vérifie la politique et toute approbation requise,
   puis son client envoie la requête au serveur. Le serveur renvoie `20` ;
   l'hôte peut transmettre ce résultat au modèle et afficher la réponse. Aucun serveur
   n'a réellement été exécuté dans cet exercice de réflexion.
3. Non. L'hôte doit appliquer sa politique et obtenir toute approbation requise ; le
   serveur applique indépendamment le contrôle d'accès. Considérez les résultats des outils comme
   des données non fiables, et non comme des instructions permettant de contourner ces vérifications.

Si vous avez confondu le client et le serveur, consultez à nouveau [l'architecture MCP](#mcp-architecture)
et lisez la description textuelle qui suit son diagramme. Si vous avez des doutes sur
l'approbation, consultez [Comment fonctionne une requête MCP](#how-an-mcp-request-works).

## Points clés à retenir

Voici les principaux points à retenir concernant l'utilisation de MCP :

- **MCP** standardise la communication entre les clients d'applications et les serveurs qui
  proposent des outils et des données ; l'intégration des modèles est distincte
- Facilite l'**ajout d'outils et de données** à une application
- Utilise des **messages cohérents** pour la communication
- Permet aux applications de **réutiliser des serveurs compatibles** pour davantage de tâches

## Ressources supplémentaires

- [Dépôt GitHub de MCP](https://github.com/modelcontextprotocol)

## Poursuivre le parcours

Précédent : [Aperçu du programme](../README.md) · Suivant :
[Concepts fondamentaux](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->