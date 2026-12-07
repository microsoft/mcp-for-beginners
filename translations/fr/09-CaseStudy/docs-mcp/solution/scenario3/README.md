# Scénario 3 : Documentation intégrée dans l’éditeur avec le serveur MCP dans VS Code

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Cette branche facultative du [cas de documentation](../../README.md) est
de niveau intermédiaire et tient dans son estimation de 45 à 90 minutes, hors configuration.
Effectuez d’abord la recherche Python locale. Vous avez besoin de VS Code, d’un accès à GitHub Copilot
d’une connexion Internet et d’un espace de travail où vous pouvez créer un
fichier à la racine de l’espace de travail `.mcp.json`. La configuration native de Copilot sélectionne un serveur distant ;
elle n’installe pas ce serveur localement.

## Vue d’ensemble

**Note de compatibilité (3 décembre 2026) :** Le point de terminaison public Learn a rejeté
la prise en charge moderne de `server/discover` lors d'une vérification directe du SDK. Les
[scénarios Python](../python/README.md) proposent une démo MCP locale fonctionnelle du 28/07/2026
et un exercice externe hérité clairement étiqueté. VS Code choisit sa propre
révision compatible ; cette configuration ne force pas la prise en charge moderne.
Utilisez la configuration native `mcpServers` de Copilot pour les nouvelles installations. L'ancien
fichier `.vscode/mcp.json` utilise un format `servers` géré par l'éditeur pour la compatibilité avec le
harnais local ; ne l'utilisez pas pour les nouvelles configurations Copilot. Les étapes de l'interface graphique
n'ont pas été testées ici, et les captures d'écran montrent un flux de configuration antérieur.

Dans ce scénario, vous apprendrez comment intégrer Microsoft Learn Docs directement dans votre environnement Visual Studio Code à l’aide du serveur MCP. Au lieu de passer constamment d’un onglet de navigateur à un autre pour chercher de la documentation, vous pouvez accéder, rechercher et référencer la documentation officielle directement dans votre éditeur. Cette approche rationalise votre flux de travail, maintient votre concentration et permet une intégration fluide avec des outils comme GitHub Copilot.

- Rechercher et lire la documentation dans VS Code sans quitter votre environnement de codage.
- Référencer la documentation et insérer des liens directement dans votre README ou vos fichiers de cours.
- Utiliser GitHub Copilot et MCP ensemble pour un flux de travail documentaire fluide et assisté par IA.

## Objectifs d’apprentissage

À la fin de ce chapitre, vous saurez comment configurer et utiliser le serveur MCP dans VS Code pour améliorer votre flux de travail documentaire et de développement. Vous serez capable de :

- Configurer votre espace de travail pour utiliser le serveur MCP lors des recherches de documentation.
- Rechercher et insérer de la documentation directement depuis VS Code.
- Combiner la puissance de GitHub Copilot et MCP pour un flux de travail plus productif, augmenté par l’IA.

Ces compétences vous aideront à rester concentré, à améliorer la qualité de la documentation et à augmenter votre productivité en tant que développeur ou rédacteur technique.

## Solution

Pour accéder à la documentation depuis l’éditeur, vous suivrez une série d’étapes qui intègrent le serveur MCP avec VS Code et GitHub Copilot. Cette solution est idéale pour les auteurs de cours, les rédacteurs de documentation et les développeurs qui souhaitent rester concentrés dans l’éditeur tout en travaillant avec la documentation et Copilot.

- Ajouter rapidement des liens de référence à un README lors de la rédaction d’un cours ou d’une documentation de projet.
- Utiliser Copilot pour générer du code et MCP pour trouver et citer instantanément les documents pertinents.
- Rester concentré dans votre éditeur et améliorer votre productivité.

### Guide étape par étape

Pour commencer, suivez ces étapes. Examinez un serveur et ses autorisations avant
d’activer ses outils ; considérez la documentation renvoyée comme des données, et non comme des instructions.

1. **Ajoutez la configuration native de Copilot :**
   À la racine de votre projet, créez `.mcp.json` et ajoutez la configuration suivante,
   ou utilisez **MCP: Add Server** dans VS Code et sélectionnez **Copilot Global** :
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   Cette configuration indique à Copilot comment se connecter au
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Le fichier [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) associé utilise le schéma `servers` géré par l’éditeur
   uniquement pour assurer la compatibilité avec les installations Local existantes. Ne le copiez pas en tant que
   `.mcp.json` natif à la racine de l’espace de travail ; utilisez plutôt l’exemple ci-dessus.
   
   ![Configuration antérieure gérée par l’éditeur montrant un fichier mcp.json dans le dossier .vscode](../../../../../../translated_images/fr/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Ouvrez le panneau GitHub Copilot Chat :**
   Si l’extension GitHub Copilot n’est pas déjà installée, accédez à la vue Extensions dans VS Code et installez-la. Vous pouvez la télécharger directement depuis le [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Ensuite, ouvrez le panneau Copilot Chat depuis la barre latérale.

   ![Étape 2 : Ouvrir le panneau Copilot Chat](../../../../../../translated_images/fr/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Activez le mode agent et vérifiez les outils :**
   Dans le panneau Copilot Chat, activez le mode agent.

   ![Étape 3 : Activer le mode agent et vérifier les outils](../../../../../../translated_images/fr/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Après avoir activé le mode agent, vérifiez que l’outil de recherche dans la documentation
   du serveur MCP est disponible. Lancez ensuite une recherche en lecture seule et examinez son résultat :
   confirmez que l’appel aboutit. Vérifiez la version du protocole négociée si
   votre client l’indique ; sinon, considérez la version comme inconnue.
   
   ![Étape 3 : Vérifier l’outil du serveur MCP](../../../../../../translated_images/fr/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Démarrez une nouvelle conversation et donnez une instruction à l’agent :**
   Ouvrez une nouvelle conversation dans le panneau Copilot Chat. Vous pouvez maintenant interroger l’agent sur la documentation. L’agent utilisera le serveur MCP pour récupérer et afficher directement dans votre éditeur la documentation Microsoft Learn pertinente.

   - *"J’essaie de rédiger un plan d’étude sur le sujet X. Je vais l’étudier pendant 8 semaines ; pour chaque semaine, suggère-moi le contenu à suivre."*

   ![Étape 4 : Donner une instruction à l’agent dans la conversation](../../../../../../translated_images/fr/step4-prompt-chat.12187bb001605efc.webp)

5. **Vérifiez la réponse :** Demandez « Trouve la présentation d’Azure Functions dans Microsoft
   Learn. » Si l’appel d’outil aboutit, attendez-vous à obtenir des liens vers la documentation et un résumé ;
   ouvrez les liens pour vérifier leur pertinence. La disponibilité des outils et les résultats exacts
   dépendent du service et de la version de votre éditeur.
   
### Requêtes d’exemple

Voici quelques requêtes exemples que vous pouvez tester. Ces requêtes démontreront comment le serveur MCP et Copilot peuvent travailler ensemble pour fournir instantanément une documentation contextuelle et des références sans quitter VS Code :

- « Montre-moi comment utiliser les triggers d’Azure Functions. »
- « Insère un lien vers la documentation officielle d’Azure Key Vault. »
- « Quelles sont les meilleures pratiques pour sécuriser les ressources Azure ? »
- « Trouve un guide de démarrage rapide pour les services Azure AI. »

## Dépannage

Si le serveur ne figure pas dans la liste, vérifiez le chemin du fichier de l’espace de travail et le JSON à l’aide du
[guide de configuration MCP de VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Si un outil répertorié échoue, vérifiez l’accès réseau et la compatibilité actuelle
du serveur. Ne supposez pas qu’un serveur configuré a accepté un appel d’outil.
Pour une solution locale fonctionnelle, revenez à la
[solution Python](../python/README.md#troubleshooting).

## Vérification et résumé

Pouvez-vous expliquer pourquoi un fichier de configuration à lui seul ne prouve pas la compatibilité ?
Il fournit une adresse ; seule une requête réussie établit que le
client et le serveur sélectionnés peuvent communiquer. Vérifiez les sources liées avant d'utiliser
la réponse, puis revenez à l’[étude de cas](../../README.md#check-your-understanding)
ou choisissez une autre étude dans l’[aperçu](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->