# Calculateur de sécurité du contenu

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilisez Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 et
LangChain4j 1.24.1. Le client MCP sélectionne explicitement `2026-07-28`, sans
solution de repli héritée.

Il s'agit d'une branche avancée facultative de la
[leçon de mise en œuvre pratique](../../../README.md), estimée à 60–120
minutes, hors configuration, téléchargements et approvisionnement cloud. Vous devriez
être à l'aise avec Java, l'exécution d'un serveur MCP HTTP et les variables d'environnement.
Les tests hors ligne ne nécessitent aucune ressource Azure ; l'exercice Web nécessite un déploiement de modèle
Microsoft Foundry, une ressource Azure Content Safety et un serveur de calculatrice
en cours d'exécution. Les services cloud peuvent entraîner des frais.

Vous suivrez un prompt à travers le filtrage, un modèle et un outil de calculatrice, et
identifierez les vérifications qui ne remplacent pas l'authentification ou l'autorisation.
LangChain4j est une bibliothèque Java qui connecte le modèle au client MCP. Un
point de terminaison est l'adresse utilisée par l'application pour accéder à un service. Un déploiement de
modèle est un modèle rendu disponible à un point de terminaison de service.

## Architecture du système

Ce projet présente une application Web qui utilise la vérification de la sécurité du contenu avant de transmettre les prompts des utilisateurs à un service de calculatrice via le protocole Model Context Protocol (MCP).

![Diagramme de séquence montrant le filtrage des prompts, les appels à la calculatrice et le filtrage des réponses.](../../../../../../translated_images/fr/plant.b079fed84e945b7c.webp)

L'étape « Afficher l'avertissement » du diagramme est incomplète pour une réponse non sécuritaire :
l'analyse de sécurité affichée inclut également le texte de la réponse signalée.

### Fonctionnement

1. **Saisie utilisateur** : l'utilisateur saisit un prompt de calcul dans l'interface Web
2. **Filtrage de sécurité du contenu (entrée)** : le prompt est analysé par l'API Azure Content Safety
3. **Décision de sécurité (entrée)** :
   - Si le contenu est sécuritaire (gravité < 2 dans toutes les catégories), il est transmis à la calculatrice
   - Si le contenu est signalé comme potentiellement préjudiciable, le processus s'arrête et renvoie un avertissement
4. **Intégration de la calculatrice** : le contenu sécuritaire est traité par LangChain4j, qui communique avec le serveur MCP de calculatrice
5. **Filtrage de sécurité du contenu (sortie)** : la réponse du bot est analysée par l'API Azure Content Safety
6. **Décision de sécurité (sortie)** :
   - Si la réponse du bot est sécuritaire, elle est affichée à l'utilisateur
   - Si la réponse du bot est signalée comme potentiellement préjudiciable, le champ de réponse
     affiche un avertissement, mais l'analyse de sécurité affichée inclut toujours le
     texte de la réponse signalée
7. **Réponse** : les résultats (s'ils sont sécuritaires) sont affichés à l'utilisateur avec les deux analyses de sécurité

## Utiliser Model Context Protocol avec des services de calculatrice

Ce projet montre comment utiliser Model Context Protocol (MCP) pour appeler des services MCP de calculatrice depuis LangChain4j. L'implémentation utilise un serveur MCP local exécuté sur le port 8080 pour fournir des opérations de calculatrice.

### Configurer Azure Content Safety

Avant d'utiliser les fonctionnalités de sécurité du contenu, vous devez créer une ressource de service Azure Content Safety :

1. Connectez-vous au [portail Azure](https://portal.azure.com)
2. Cliquez sur « Créer une ressource » et recherchez « Content Safety »
3. Sélectionnez « Content Safety » et cliquez sur « Créer »
4. Saisissez un nom unique pour votre ressource
5. Sélectionnez votre abonnement et votre groupe de ressources (ou créez-en un nouveau)
6. Choisissez une région prise en charge (consultez la [disponibilité des régions](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) pour plus de détails)
7. Sélectionnez un niveau tarifaire approprié
8. Cliquez sur « Créer » pour déployer la ressource
9. Une fois le déploiement terminé, cliquez sur « Accéder à la ressource »
10. Dans le volet de gauche, sous « Gestion des ressources », sélectionnez « Clés et point de terminaison »
11. Copiez l'une des clés et l'URL du point de terminaison pour l'étape suivante

### Configurer les variables d'environnement

Définissez le point de terminaison du modèle Microsoft Foundry, la clé API et le nom
de votre déploiement existant dans le terminal qui démarrera l'application. L'exemple suivant
est destiné à PowerShell ; remplacez les espaces réservés localement et ne validez jamais de clés :

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

Dans un shell POSIX, utilisez plutôt `export` :

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Pour les fonctionnalités de sécurité du contenu, définissez :
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

L'application nécessite des informations d'identification valides. Si les paramètres de Content Safety sont
absents, des valeurs fictives sont utilisées, et celles-ci ne permettent pas l'authentification ; l'absence d'un
point de terminaison de modèle empêche également le démarrage. Ne collez pas de secrets dans les prompts et
ne partagez pas de sortie de terminal qui en contient.

### Démarrer le serveur MCP de calculatrice

Dans un terminal distinct, suivez les
[instructions du serveur de calculatrice Java](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
pour compiler et exécuter le serveur sur localhost:8080. Laissez-le en cours d'exécution pendant l'utilisation
de l'application. Le client se connecte à `http://127.0.0.1:8080/mcp` via HTTP
Streamable.

## Description du projet

Ce projet montre l'intégration de Model Context Protocol (MCP) avec LangChain4j pour appeler des services de calculatrice. Voici quelques fonctionnalités clés :

- Utilisation de MCP pour se connecter à un service de calculatrice pour des opérations mathématiques de base
- Vérification de la sécurité du contenu à deux niveaux, pour les prompts des utilisateurs et les réponses du bot
- Intégration d'un modèle Microsoft Foundry déployé via LangChain4j
- Utilisation du transport HTTP Streamable pour MCP (LangChain4j `StreamableHttpMcpTransport`)
- Développé avec Java 25 LTS, Spring Boot 4.1.2 et LangChain4j 1.24.1

## Compilation et tests

```powershell
mvn clean verify
```

Exécutez cette commande depuis `04-PracticalImplementation/samples/java/containerapp` et
attendez-vous à `BUILD SUCCESS` de Maven. Si Maven ou Java est introuvable, vérifiez les
versions installées et le `PATH` du terminal ; si les téléchargements de dépendances échouent, vérifiez
la connexion au registre et réessayez après avoir diagnostiqué l'erreur.

Les tests hors ligne démarrent un serveur de test local et vérifient que le client MCP peut
découvrir, répertorier et appeler des outils avec la version et les en-têtes HTTP requis.
D'autres tests remplacent le modèle et les services Content Safety par des doublures de test,
afin de vérifier le filtrage des entrées et des sorties sans Azure. La liste des outils de
calculatrice est fixe ; le client ne s'abonne pas aux modifications de cette liste.

Microsoft Entra ID est le service de gestion des identités et des accès de Microsoft.
Les appels réels à Content Safety et aux modèles Microsoft Foundry, Entra ID et les
déploiements Azure nécessitent des informations d'identification distinctes et doivent être vérifiés séparément.
L'application Web se lie à `127.0.0.1` par défaut ; vérifiez l'authentification et les protections
HTTP avant de l'exposer au-delà de votre machine.

## Intégration de Content Safety

Le projet filtre à la fois les entrées utilisateur et les réponses du système :

1. **Filtrage des entrées** : tous les prompts des utilisateurs sont analysés afin de détecter des catégories de contenu préjudiciable, comme les discours haineux, la violence, l'automutilation et le contenu sexuel, avant leur traitement.

2. **Filtrage des sorties** : le système vérifie les réponses générées à l'aide des mêmes
filtres de sécurité du contenu. L'analyse affiche le texte vérifié,
y compris les réponses signalées.

Le filtrage réduit les risques, mais ne garantit pas que tout contenu préjudiciable sera
détecté. Examinez les catégories et les seuils du service en fonction de votre cas d'utilisation.

## Client Web

L'application comprend une interface Web conviviale qui permet aux utilisateurs d'interagir avec le système de calculatrice avec sécurité du contenu :

### Fonctionnalités de l'interface Web

- Formulaire simple et intuitif pour saisir des prompts de calcul
- Validation de sécurité du contenu à deux niveaux (entrée et sortie)
- Retour en temps réel sur la sécurité des prompts et des réponses
- Indicateurs de sécurité avec code couleur pour faciliter l'interprétation
- Interface épurée et adaptative, compatible avec divers appareils
- Exemples de prompts sécuritaires pour guider les utilisateurs

### Utiliser le client Web

1. Démarrez l'application :
   ```sh
   mvn spring-boot:run
   ```

2. Ouvrez votre navigateur et accédez à `http://localhost:8087`

3. Saisissez un prompt de calcul dans la zone de texte prévue à cet effet (p. ex., « Calcule la somme de 24.5 et 17.3 »)

4. Cliquez sur « Soumettre » pour traiter votre demande

5. Consultez les résultats, qui comprendront :
   - L'analyse de sécurité du contenu de votre prompt
   - Le résultat du calcul (si le prompt était sécuritaire)
   - L'analyse de sécurité du contenu de la réponse du bot
   - Tout avertissement de sécurité si l'entrée ou la sortie a été signalée

Pour l'exemple ci-dessus, une réponse réussie devrait afficher le résultat `41.8`
ainsi que les deux analyses de sécurité. La formulation du modèle peut varier. Si le démarrage échoue,
vérifiez les variables d'environnement et confirmez que la calculatrice écoute sur
le port 8080. Si le filtrage ou les appels au modèle échouent, vérifiez le point de terminaison,
le déploiement, les informations d'identification et l'accès au service ; ne publiez pas vos informations d'identification lorsque
vous partagez des erreurs. Appuyez sur Ctrl+C dans chaque terminal pour arrêter les deux processus locaux.
Supprimez toutes les ressources cloud créées uniquement pour cet exercice une fois terminé.

## Vérifier et poursuivre

**Vérification :** Le fait de réussir le filtrage des entrées signifie-t-il que la réponse générée est sécuritaire
ou que l'utilisateur est autorisé à appeler un outil ? Non. L'application filtre la
réponse séparément, et le filtrage n'accorde aucune autorisation et ne garantit pas
la sécurité.

L'application filtre le prompt, appelle le modèle et la calculatrice pour les entrées acceptées,
puis filtre la réponse. Cet exemple est une démonstration locale, et non une
frontière de sécurité de production.
Retournez à l'[exercice de la leçon](../../../README.md#exercise) ou passez aux
[meilleures pratiques](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->