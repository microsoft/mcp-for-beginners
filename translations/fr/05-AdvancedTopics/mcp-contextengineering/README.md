# Ingénierie du contexte dans l’écosystème MCP

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Les exemples de contexte exécutables utilisent Python **3.13.17** et le SDK officiel
`mcp` **2.3.0**, épinglé dans [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Étape 5 · Avancé · Durée estimée : 60–120 minutes**, hors configuration, téléchargements
et provisionnement cloud. Terminez le [module 09](../../09-CaseStudy/README.md)
et la [leçon sur le contexte explicite](../mcp-root-contexts/README.md).
La tokenisation découpe le texte en unités traitées par un modèle ; les jetons ne
correspondent pas toujours un à un aux mots.

MCP ne conserve pas implicitement une conversation et n’initialise pas de session de protocole.
Transmettez le contexte sélectionné dans les arguments des outils ou les URI de ressources, et utilisez des
handles autorisés, créés par le serveur, pour l’état applicatif entre les appels. La
[leçon sur le contexte explicite](../mcp-root-contexts/README.md) présente des alternatives
aux Roots obsolètes. Les journaux opérationnels sont envoyés vers stderr ou
OpenTelemetry plutôt que vers une capacité de journalisation du protocole obsolète.

## Aperçu

L’ingénierie du contexte est un concept émergent dans le domaine de l’IA, qui étudie la manière dont les informations sont structurées, fournies et maintenues au cours des interactions entre les clients et les services d’IA. À mesure que l’écosystème du Model Context Protocol (MCP) évolue, il devient de plus en plus important de comprendre comment gérer efficacement le contexte. Ce module présente le concept d’ingénierie du contexte et explore ses applications potentielles dans les implémentations MCP.

## Objectifs d’apprentissage

À la fin de ce module, vous serez en mesure de :

- Comprendre le concept émergent d’ingénierie du contexte et son rôle potentiel dans les applications MCP
- Identifier les principaux défis de gestion du contexte auxquels répond la conception du protocole MCP
- Explorer des techniques permettant d’améliorer les performances des modèles grâce à une meilleure gestion du contexte
- Examiner des approches de mesure et d’évaluation de l’efficacité du contexte
- Appliquer ces concepts émergents pour améliorer les expériences d’IA au moyen du framework MCP

## Introduction à l’ingénierie du contexte

L’ingénierie du contexte est un concept émergent axé sur la conception et la gestion délibérées du flux d’informations entre les utilisateurs, les applications et les modèles d’IA. Contrairement à des domaines établis tels que l’ingénierie des prompts, l’ingénierie du contexte est encore définie par les praticiens qui cherchent à résoudre les difficultés propres à la mise à disposition des modèles d’IA des bonnes informations au bon moment.

Avec l’évolution des grands modèles de langage (LLM), l’importance du contexte est devenue de plus en plus évidente. La qualité, la pertinence et la structure du contexte que nous fournissons ont une incidence directe sur les résultats des modèles. L’ingénierie du contexte étudie cette relation et cherche à élaborer des principes pour une gestion efficace du contexte.

> « En 2025, les modèles disponibles sont extrêmement intelligents. Mais même l’être humain le plus intelligent ne peut pas faire son travail efficacement sans le contexte de ce qu’on lui demande de faire... L’“ingénierie du contexte” est le niveau suivant de l’ingénierie des prompts. Il s’agit d’automatiser cela dans un système dynamique. » — Walden Yan, Cognition AI

L’ingénierie du contexte pourrait englober :

1. **Sélection du contexte** : déterminer quelles informations sont pertinentes pour une tâche donnée
2. **Structuration du contexte** : organiser les informations pour maximiser la compréhension du modèle
3. **Transmission du contexte** : optimiser la manière et le moment où les informations sont envoyées aux modèles
4. **Maintien du contexte** : gérer l’état et l’évolution du contexte au fil du temps
5. **Évaluation du contexte** : mesurer et améliorer l’efficacité du contexte

Ces domaines d’intérêt sont particulièrement pertinents pour l’écosystème MCP, qui fournit un moyen standardisé aux applications de transmettre du contexte aux LLM.


## Perspective du parcours du contexte

Une façon de visualiser l’ingénierie du contexte consiste à suivre le parcours des informations dans un système MCP :

```mermaid
graph LR
    A[User Input] --> B[Context Assembly]
    B --> C[Model Processing]
    C --> D[Response Generation]
    D --> E[State Management]
    E -->|Next Interaction| A
    
    style A fill:#A8D5BA,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#7FB3D5,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#C39BD3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

### Étapes clés du parcours du contexte :

1. **Entrée utilisateur** : informations brutes provenant de l’utilisateur (texte, images, documents)
2. **Assemblage du contexte** : combinaison de l’entrée utilisateur avec le contexte système, l’historique de la conversation et d’autres informations récupérées
3. **Traitement par le modèle** : le modèle d’IA traite le contexte assemblé
4. **Génération de la réponse** : le modèle produit des résultats à partir du contexte fourni
5. **Gestion de l’état** : le système met à jour son état interne en fonction de l’interaction

Cette perspective met en évidence la nature dynamique du contexte dans les systèmes d’IA et soulève des questions importantes sur la meilleure façon de gérer les informations à chaque étape.

## Principes émergents de l’ingénierie du contexte

À mesure que le domaine de l’ingénierie du contexte prend forme, certains principes préliminaires commencent à se dégager des pratiques des spécialistes. Ces principes peuvent éclairer les choix d’implémentation MCP :

### Principe 1 : Partager un contexte pertinent et autorisé

Maintenez la cohérence des éléments probants nécessaires à une décision entre les composants
autorisés à prendre cette décision. Ne partagez pas des historiques entiers, des identifiants,
ni des documents privés dans le seul but d’éviter la fragmentation. Sélectionnez les éléments probants pertinents,
préservez leur provenance et appliquez les autorisations de chaque destinataire.

```mermaid
graph TD
    subgraph "Fragmented Context Approach"
    A1[Agent 1] --- C1[Context 1]
    A2[Agent 2] --- C2[Context 2]
    A3[Agent 3] --- C3[Context 3]
    end
    
    subgraph "Unified Context Approach"
    B1[Agent] --- D1[Authorized shared evidence]
    end
    
    style A1 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A2 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A3 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B1 fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C1 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C2 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C3 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D1 fill:#D7BDE2,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Dans les applications MCP, transmettez des ensembles explicites d’éléments probants entre les limites
autorisées. La cohérence ne prime pas sur le principe du moindre privilège.

### Principe 2 : Reconnaître que les actions impliquent des décisions implicites

Chaque action entreprise par un modèle implique des décisions implicites sur la manière d’interpréter le contexte. Lorsque plusieurs composants agissent à partir de contextes différents, ces décisions implicites peuvent entrer en conflit et produire des résultats incohérents.

Ce principe a des implications importantes pour les applications MCP :
- Privilégier le traitement linéaire des tâches complexes plutôt que l’exécution parallèle avec un contexte fragmenté
- Fournir à chaque point de décision les informations pertinentes qu’il est autorisé à lire
- Préserver les décisions antérieures et les identifiants de source sans transmettre de secrets

### Principe 3 : Équilibrer la profondeur du contexte et les limites de la fenêtre

À mesure que les conversations et les processus s’allongent, les fenêtres de contexte finissent par déborder. L’ingénierie efficace du contexte explore des approches permettant de gérer cette tension entre un contexte complet et les limites techniques.

Parmi les approches à l’étude :
- La compression du contexte, qui préserve les informations essentielles tout en réduisant l’utilisation de jetons
- Le chargement progressif du contexte en fonction de sa pertinence pour les besoins actuels
- Le résumé des interactions précédentes tout en préservant les décisions et les faits clés

## Défis liés au contexte et conception du protocole MCP

Le Model Context Protocol (MCP) a été conçu en tenant compte des défis particuliers de la gestion du contexte. Comprendre ces défis aide à expliquer certains aspects clés de la conception du protocole MCP :


### Défi 1 : Limites de la fenêtre de contexte
La plupart des modèles d’IA ont une taille fixe de fenêtre de contexte, ce qui limite la quantité d’informations qu’ils peuvent traiter à la fois.

**Réponse de conception de MCP :** 
- Le protocole prend en charge un contexte structuré fondé sur des ressources, auxquelles il est possible de faire référence efficacement
- Les ressources peuvent être paginées et chargées progressivement

### Défi 2 : Détermination de la pertinence
Il est difficile de déterminer quelles informations sont les plus pertinentes à inclure dans le contexte.

**Réponse de conception de MCP :**
- Des outils flexibles permettent de récupérer dynamiquement les informations selon les besoins
- Des prompts structurés permettent d’organiser le contexte de manière cohérente

### Défi 3 : Persistance du contexte
La gestion de l’état entre les interactions nécessite un suivi attentif du contexte.

**Réponse de conception de MCP :**
- Aucune session de protocole ni aucun historique de conversation implicites
- État applicatif explicite transmis sous forme d’arguments ou de handles autorisés
- Nouvelle autorisation, expiration et révocation lors de la résolution d’un handle enregistré

### Défi 4 : Contexte multimodal
Les différents types de données (texte, images, données structurées) nécessitent des traitements différents.

**Réponse de conception de MCP :**
- La conception du protocole prend en charge divers types de contenu
- Représentation normalisée des informations multimodales

### Défi 5 : Sécurité et confidentialité
Le contexte contient souvent des informations sensibles qui doivent être protégées.

**Réponse de conception de MCP :**
- Limites clairement définies entre les responsabilités du client et du serveur
- Options de traitement local pour réduire au minimum l’exposition des données

Comprendre ces défis et la manière dont MCP y répond constitue une base pour explorer des techniques plus avancées d’ingénierie du contexte.

## Approches émergentes en ingénierie du contexte

À mesure que le domaine de l’ingénierie du contexte se développe, plusieurs approches prometteuses émergent. Elles reflètent les réflexions actuelles plutôt que des bonnes pratiques établies et évolueront probablement à mesure que nous acquerrons davantage d’expérience avec les implémentations MCP.

### 1. Traitement linéaire à fil unique

Contrairement aux architectures multi-agents qui répartissent le contexte, certains spécialistes constatent qu’un traitement linéaire à fil unique produit des résultats plus cohérents. Cette approche s’accorde avec le principe de maintien d’un contexte unifié.
Le diagramme suivant montre une tâche qui passe par trois étapes de traitement
séquentielles avant de produire un résultat.

```mermaid
graph TD
    A[Task Start] --> B[Process Step 1]
    B --> C[Process Step 2]
    C --> D[Process Step 3]
    D --> E[Result]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Le traitement linéaire permet à chaque étape de recevoir les résultats de l’étape précédente. Est-il
plus fiable ou efficace que le traitement parallèle dépend de la tâche ;
comparez les deux approches avec le même ensemble d’évaluation.

### 2. Segmentation et hiérarchisation du contexte

Découper les contextes volumineux en éléments gérables et donner la priorité aux informations les plus importantes.

Commencez avec le [serveur de contexte](../../../../05-AdvancedTopics/samples/advanced_server.py) et le
[client](../../../../05-AdvancedTopics/samples/advanced_client.py) exécutables. Le serveur expose un
catalogue de sources autorisées et un modèle d’URI de ressource documentaire ; le client sélectionne un document et
transmet un handle explicite entre les appels d’outils. Le jeu de données d’exemple n’implémente ni segmentation, ni classement, ni génération.

Pour un corpus plus vaste, autorisez les documents avant leur classement, divisez-les en
segments de taille limitée, classez-les par rapport à la requête et conservez les identifiants de source lors de
l’assemblage du contexte sélectionné. Mesurez le rappel et l’utilisation des jetons à partir d’un
ensemble d’évaluation fixe. Il s’agit d’une logique de récupération propre à l’application, et non d’une
fonctionnalité MCP. Ne partagez que le contexte pertinent et autorisé, pas tous les
documents disponibles.

Depuis `05-AdvancedTopics`, exécutez l’exemple :

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Le jeu de données d’exemple utilise des documents publics locaux ; il n’interroge pas un index de récupération
en production et n’évalue pas les résultats d’un modèle. Pour évaluer séparément ces aspects, configurez les
fournisseurs et comparez les résultats à un jeu de données d’évaluation.

Vérifiez que la sortie contient les entrées de catalogue `security` et `weather`, suivies
du document météo sélectionné et d’un résumé pour débutants. Le handle de contexte
fait référence à un état conservé par le serveur ; ce n’est ni un identifiant d’accès ni une session de protocole.
Si le client ne peut pas importer `mcp`, activez l’environnement à partir de la
[configuration du module](../README.md#run-and-validate), puis relancez-le.

Faites ce test : si la question porte sur la météo, quel jeu de données d’exemple faut-il
sélectionner, et faut-il envoyer tout le catalogue comme contexte privé ? Sélectionnez
`weather` et n’envoyez que les informations pertinentes et autorisées. Le catalogue est
synthétique ; le sélectionner ne prouve pas la qualité d’un système de récupération en production.

### 3. Chargement progressif du contexte

Charger le contexte progressivement selon les besoins plutôt que tout à la fois.
Dans le diagramme suivant, une application envoie une requête initiale, le serveur
interroge le modèle avec un contexte minimal et, si nécessaire, ajoute du contexte avant
de renvoyer une réponse finale à l’utilisateur.

```mermaid
sequenceDiagram
    participant User
    participant App
    participant MCP Server
    participant AI Model

    User->>App: Ask Question
    App->>MCP Server: Initial Request
    MCP Server->>AI Model: Minimal Context
    AI Model->>MCP Server: Initial Response
    
    alt Needs More Context
        MCP Server->>MCP Server: Identify Missing Context
        MCP Server->>MCP Server: Load Additional Context
        MCP Server->>AI Model: Enhanced Context
        AI Model->>MCP Server: Final Response
    end
    
    MCP Server->>App: Response
    App->>User: Answer
```

Le chargement progressif du contexte commence par un contexte minimal et ne l’élargit qu’en cas de nécessité. Cela peut réduire considérablement l’utilisation de jetons pour les requêtes simples tout en permettant de traiter les questions complexes.

### 4. Compression et résumé du contexte

Réduire la taille du contexte tout en préservant les informations essentielles.

```mermaid
graph TD
    A[Full Context] --> B[Compression Model]
    B --> C[Compressed Context]
    C --> D[Main Processing Model]
    D --> E[Response]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

La compression du contexte porte sur :
- La suppression des informations redondantes
- Le résumé des contenus longs
- L’extraction des faits et détails clés
- La préservation des éléments essentiels du contexte
- L’optimisation de l’efficacité en jetons

Cette approche peut être particulièrement utile pour maintenir de longues conversations dans les limites des fenêtres de contexte ou pour traiter efficacement de gros documents. Certains spécialistes utilisent des modèles spécialisés précisément pour la compression du contexte et le résumé de l’historique des conversations.


## Considérations exploratoires sur l’ingénierie du contexte

À mesure que nous explorons le domaine émergent de l’ingénierie du contexte, plusieurs considérations méritent d’être gardées à l’esprit lors de l’utilisation d’implémentations MCP. Il ne s’agit pas de bonnes pratiques prescriptives, mais plutôt de pistes d’exploration susceptibles d’apporter des améliorations dans votre cas d’utilisation particulier.

### Tenez compte de vos objectifs liés au contexte

Avant de mettre en œuvre des solutions complexes de gestion du contexte, définissez clairement ce que vous cherchez à accomplir :
- De quelles informations précises le modèle a-t-il besoin pour réussir ?
- Quelles informations sont essentielles et lesquelles sont complémentaires ?
- Quelles sont vos contraintes de performances (latence, limites de jetons, coûts) ?

### Explorez les approches de contexte en couches

Certains spécialistes obtiennent de bons résultats en organisant le contexte en couches conceptuelles :
- **Couche centrale** : informations essentielles dont le modèle a toujours besoin
- **Couche situationnelle** : contexte propre à l’interaction en cours
- **Couche complémentaire** : informations supplémentaires qui peuvent être utiles
- **Couche de secours** : informations consultées uniquement en cas de besoin

### Étudiez les stratégies de récupération

L’efficacité de votre contexte dépend souvent de la manière dont vous récupérez les informations :
Un embedding est une représentation numérique utilisée pour comparer la similarité sémantique.

- La recherche sémantique et les embeddings pour trouver des informations conceptuellement pertinentes
- La recherche par mots-clés pour trouver des détails factuels précis
- Des approches hybrides combinant plusieurs méthodes de récupération
- Le filtrage des métadonnées pour restreindre le périmètre selon les catégories, les dates ou les sources

### Expérimentez avec la cohérence du contexte

La structure et le déroulement de votre contexte peuvent influer sur la compréhension du modèle :
- Regrouper les informations connexes
- Utiliser une mise en forme et une organisation cohérentes
- Maintenir un ordre logique ou chronologique lorsque cela convient
- Éviter les informations contradictoires

### Évaluez les compromis des architectures multi-agents

Bien que les architectures multi-agents soient répandues dans de nombreux frameworks d’IA, elles posent d’importants défis pour la gestion du contexte :
- La fragmentation du contexte peut entraîner des décisions incohérentes entre les agents
- Le traitement parallèle peut introduire des conflits difficiles à résoudre
- La surcharge de communication entre les agents peut annuler les gains de performances
- Une gestion complexe de l’état est nécessaire pour maintenir la cohérence

Dans de nombreux cas, une approche à agent unique accompagnée d’une gestion complète du contexte peut produire des résultats plus fiables que plusieurs agents spécialisés disposant d’un contexte fragmenté.

### Élaborez des méthodes d’évaluation

Pour améliorer l’ingénierie du contexte au fil du temps, réfléchissez à la manière dont vous mesurerez la réussite :
- Tester en A/B différentes structures de contexte
- Surveiller l’utilisation des jetons et les temps de réponse
- Suivre la satisfaction des utilisateurs et les taux d’achèvement des tâches
- Analyser quand et pourquoi les stratégies de contexte échouent

Ces considérations sont des domaines d’exploration actifs en ingénierie du contexte. À mesure que le domaine mûrit, des modèles et des pratiques plus précis émergeront probablement.

## Mesurer l’efficacité du contexte : un cadre en évolution

Alors que l’ingénierie du contexte émerge en tant que concept, les spécialistes commencent à étudier comment en mesurer l’efficacité. Il n’existe pas encore de cadre établi, mais diverses métriques sont envisagées et pourraient orienter les travaux futurs.

### Dimensions potentielles de mesure


#### 1. Considérations sur l’efficacité des entrées

- **Ratio contexte-réponse** : quelle quantité de contexte faut-il par rapport à la taille de la réponse ?
- **Utilisation des jetons** : Quel pourcentage des jetons de contexte fournis semble influencer la réponse ?
- **Réduction du contexte** : Dans quelle mesure pouvons-nous compresser les informations brutes ?

#### 2. Considérations relatives aux performances

- **Impact sur la latence** : Quel effet la gestion du contexte a-t-elle sur le temps de réponse ?
- **Économie de jetons** : Optimisons-nous efficacement l’utilisation des jetons ?
- **Précision de la récupération** : Dans quelle mesure les informations récupérées sont-elles pertinentes ?
- **Utilisation des ressources** : Quelles ressources informatiques sont nécessaires ?

#### 3. Considérations relatives à la qualité

- **Pertinence de la réponse** : Dans quelle mesure la réponse répond-elle à la requête ?
- **Exactitude factuelle** : La gestion du contexte améliore-t-elle l’exactitude factuelle ?
- **Cohérence** : Les réponses sont-elles cohérentes pour des requêtes similaires ?
- **Taux d’hallucination** : Un meilleur contexte réduit-il les hallucinations du modèle ?

#### 4. Considérations relatives à l’expérience utilisateur

- **Taux de suivi** : À quelle fréquence les utilisateurs ont-ils besoin de clarifications ?
- **Réalisation des tâches** : Les utilisateurs parviennent-ils à atteindre leurs objectifs ?
- **Indicateurs de satisfaction** : Comment les utilisateurs évaluent-ils leur expérience ?

### Approches exploratoires de la mesure

Lorsque vous expérimentez l’ingénierie du contexte dans des implémentations MCP, envisagez les approches exploratoires suivantes :

1. **Comparaisons de référence** : Établissez une référence à l’aide d’approches simples du contexte avant de tester des méthodes plus sophistiquées

2. **Modifications incrémentielles** : Modifiez un aspect de la gestion du contexte à la fois afin d’en isoler les effets

3. **Évaluation centrée sur l’utilisateur** : Combinez des indicateurs quantitatifs avec les commentaires qualitatifs des utilisateurs

4. **Analyse des échecs** : Examinez les cas où les stratégies de contexte échouent afin de comprendre les améliorations possibles

5. **Évaluation multidimensionnelle** : Tenez compte des compromis entre efficacité, qualité et expérience utilisateur

Cette approche expérimentale et multidimensionnelle de la mesure correspond à la nature émergente de l’ingénierie du contexte.

## Réflexions finales

L’ingénierie du contexte est un domaine d’exploration émergent qui pourrait s’avérer essentiel à l’efficacité des applications MCP. En réfléchissant attentivement à la circulation de l’information dans votre système, vous pouvez potentiellement créer des expériences d’IA plus efficaces, plus précises et plus utiles pour les utilisateurs.

Les techniques et approches présentées dans ce module constituent des pistes de réflexion préliminaires dans ce domaine, et non des pratiques établies. L’ingénierie du contexte pourrait devenir une discipline mieux définie à mesure que les capacités de l’IA évoluent et que notre compréhension s’approfondit. Pour l’instant, l’expérimentation associée à une mesure rigoureuse semble être l’approche la plus productive.

## Orientations futures possibles

Le domaine de l’ingénierie du contexte en est encore à ses débuts, mais plusieurs pistes prometteuses se dessinent :

- Les principes de l’ingénierie du contexte pourraient avoir un impact important sur les performances des modèles, l’efficacité, l’expérience utilisateur et la fiabilité
- Les approches à un seul fil d’exécution, avec une gestion complète du contexte, pourraient surpasser les architectures multi-agents dans de nombreux cas d’utilisation
- Des modèles spécialisés de compression du contexte pourraient devenir des composants standard des pipelines d’IA
- La tension entre l’exhaustivité du contexte et les limites de jetons sera probablement un moteur d’innovation dans la gestion du contexte
- À mesure que les modèles gagneront en capacité à communiquer efficacement comme les humains, la véritable collaboration multi-agents pourrait devenir plus viable
- Les implémentations MCP pourraient évoluer vers la standardisation des modèles de gestion du contexte issus des expérimentations actuelles

Le diagramme suivant illustre un cycle : l’exploration mène à l’émergence de
modèles, la validation à des pratiques établies, l’application à de nouveaux défis,
et l’innovation ramène à l’exploration.

```mermaid
graph TD
    A[Early Explorations] -->|Experimentation| B[Emerging Patterns]
    B -->|Validation| C[Established Practices]
    C -->|Application| D[New Challenges]
    D -->|Innovation| A
    
    style A fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F4D03F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

## Ressources

### Ressources officielles MCP
- [Site web du Model Context Protocol](https://modelcontextprotocol.io/)
- [Spécification du Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [Documentation MCP](https://modelcontextprotocol.io/docs)
- [SDK MCP pour C#](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK MCP pour Python](https://github.com/modelcontextprotocol/python-sdk)
- [SDK MCP pour TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Outil de test visuel pour les serveurs MCP

### Articles sur l’ingénierie du contexte
- [Ne créez pas de systèmes multi-agents : principes de l’ingénierie du contexte](https://cognition.ai/blog/dont-build-multi-agents) - Réflexions de Walden Yan sur les principes de l’ingénierie du contexte
- [Guide pratique de création d’agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - Guide d’OpenAI sur la conception efficace d’agents
- [Créer des agents efficaces](https://www.anthropic.com/engineering/building-effective-agents) - Approche d’Anthropic en matière de développement d’agents

### Recherches connexes
- [Augmentation dynamique de la récupération pour les grands modèles linguistiques](https://arxiv.org/abs/2310.01487) - Recherche sur les approches de récupération dynamique
- [Perdus au milieu : comment les modèles linguistiques utilisent les longs contextes](https://arxiv.org/abs/2307.03172) - Recherche importante sur les modèles de traitement du contexte
- [Génération d’images conditionnée par du texte hiérarchique avec des représentations latentes CLIP](https://arxiv.org/abs/2204.06125) - Article sur DALL-E 2 apportant des éclairages sur la structuration du contexte
- [Étude du rôle du contexte dans les architectures de grands modèles linguistiques](https://aclanthology.org/2023.findings-emnlp.124/) - Recherches récentes sur la gestion du contexte
- [Collaboration multi-agents : une étude](https://arxiv.org/abs/2304.03442) - Recherche sur les systèmes multi-agents et leurs défis

### Ressources supplémentaires
- [Gérer l’historique des conversations et les fenêtres de contexte](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG : sélection dynamique des communautés](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Documentation de Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Boîte à outils Microsoft Foundry pour Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Et ensuite 

**Précédent :** [Intégration de l’agent Foundry](../mcp-foundry-agent-integration/README.md) ·
**Suivant :** [Transport personnalisé MCP](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->