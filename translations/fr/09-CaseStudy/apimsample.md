# Étude de cas : exposer une API REST dans API Management en tant que serveur MCP

Cette leçon s'appuie sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** intermédiaire. **Durée :** 20 à 40 minutes, hors configuration du compte et
approvisionnement cloud. Terminez le [cas de la documentation](./docs-mcp/README.md)
et consultez d'abord les informations sur la [sécurité](../02-Security/README.md). L'exercice
sans frais ci-dessous ne nécessite que le scénario d'exemple ; la visite guidée
facultative du portail nécessite un abonnement Azure, une instance API Management, une API REST
importée, VS Code et l'accès à Copilot. Les ressources Azure peuvent entraîner des frais.

Un point de terminaison d'API est une adresse pour une opération. Une passerelle se place devant une
API et applique aux requêtes les règles configurées. Un jeton Web JSON (JWT) peut transporter
des revendications utilisées pour l'autorisation ; une limitation de débit plafonne le nombre de requêtes sur une période donnée.

## Objectifs d'apprentissage

- Expliquer comment une opération d'API devient un outil MCP via une passerelle.
- Choisir une opération en lecture seule et déterminer ses besoins en matière d'accès et de limitation de débit.

Azure API Management place une passerelle devant les API. Selon votre
configuration, elle peut vérifier les informations d'identification, limiter le débit des requêtes et acheminer
les requêtes vers des points de terminaison principaux. Elle propose également des
[fonctionnalités de passerelle d'IA](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Pourquoi MCP + Azure API Management ?

Un outil MCP peut utiliser une opération d'API existante. API Management expose certaines
opérations via un serveur MCP tout en appliquant les stratégies de passerelle que vous configurez.

## Présentation

Cette étude de cas explore comment exposer certaines opérations d'API en tant qu'outils MCP.

Le flux de travail facultatif dans le portail suit les
[instructions d'API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
La prise en charge de la révision cible par votre déploiement doit être testée séparément.
Pour vérifier la prise en charge de MCP 2026-07-28 pour le point de terminaison HTTP en continu,
utilisez un client SDK moderne strict
pour transmettre `server/discover`, inspecter `supportedVersions` et tester
`tools/list` ainsi qu'un `tools/call` en lecture seule. Le
[client de la documentation](./docs-mcp/solution/python/README.md) illustre cette
frontière de découverte ; un déploiement APIM nécessite également sa propre configuration d'authentification.

## Fonctionnalités clés

- Choisir les opérations exposées en tant qu'outils.
- Configurer des stratégies, comme une limitation de débit, pour ces opérations.

## S'exercer sans déployer

Imaginez une API avec `GET /orders/{id}` et `DELETE /orders/{id}`. Choisissez l'opération
`GET` en lecture seule comme premier outil. Notez l'ID de commande requis,
l'autorisation requise pour l'appelant et ce qui devrait se passer si la commande est
introuvable. Une limitation de débit protège la capacité, mais n'autorise pas l'accès ; n'exposez pas
l'opération de suppression sans besoin métier explicite et approbation.

## Facultatif : importer une API

Si votre instance API Management ne contient aucune API, suivez les instructions
[Importer et publier une API principale](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Facultatif : exposer une API en tant que serveur MCP

Pour exposer les points de terminaison de l'API, suivez ces étapes :

1. Accédez au portail Azure à l'adresse suivante <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Accédez à votre instance API Management.

1. Dans le menu de gauche, sélectionnez APIs > MCP Servers > + Create new MCP Server.

1. Dans API, sélectionnez une API REST à exposer en tant que serveur MCP.

1. Sélectionnez une ou plusieurs opérations d'API à exposer en tant qu'outils. Vous pouvez sélectionner toutes les opérations ou uniquement certaines opérations.

    ![Sélectionner les méthodes à exposer](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Sélectionnez **Create**.

1. Accédez aux options de menu **APIs** et **MCP Servers** ; vous devriez voir ce qui suit :

    ![Voir le serveur MCP dans le volet principal](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    Le serveur MCP est créé et les opérations de l'API sont exposées en tant qu'outils. Le serveur MCP figure dans le volet MCP Servers. La colonne URL affiche le point de terminaison du serveur MCP que vous pouvez appeler pour effectuer des tests ou utiliser dans une application cliente.

## Facultatif : configurer des stratégies

Les stratégies sont des règles XML appliquées aux requêtes. L'exemple suivant limite les appels
en fonction de l'adresse IP du client. Une limitation de débit ne remplace pas l'authentification ou l'autorisation.

Voici comment configurer une stratégie de limitation de débit pour votre serveur MCP :

1. Dans le portail, sous APIs, sélectionnez **MCP Servers**.

1. Sélectionnez le serveur MCP que vous avez créé.

1. Dans le menu de gauche, sous MCP, sélectionnez **Policies**.

1. Dans l'éditeur de stratégies, ajoutez ou modifiez les stratégies à appliquer aux outils du serveur MCP. Les stratégies sont définies au format XML. Par exemple, vous pouvez ajouter une stratégie pour limiter les appels aux outils du serveur MCP (dans cet exemple, 5 appels par période de 30 secondes et par adresse IP du client). Voici le code XML qui applique cette limitation de débit :

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Voici une image de l'éditeur de stratégies :

    ![Éditeur de stratégies](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Essayer

Vérifions que notre serveur MCP fonctionne comme prévu.

> [!NOTE]
> Azure API Management expose actuellement ce serveur via le point de terminaison
> HTTP en continu `/mcp`. Le transport HTTP+SSE `/sse`, plus ancien, est obsolète et
> ne doit être utilisé qu'avec des clients hérités.

VS Code avec GitHub Copilot est l'application hôte ; elle crée un client MCP
pour chaque serveur configuré. Pour une configuration native, utilisez **MCP: Add Server** et enregistrez
le serveur dans **Copilot Global** ou, si cette option est proposée, dans un fichier `.mcp.json` à la racine de l'espace de travail.
Ces emplacements natifs utilisent le schéma `mcpServers` :

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

N'utilisez pas `.vscode/mcp.json` pour une nouvelle configuration Copilot. Ce fichier géré par l'éditeur
utilise le schéma `servers` pour le harness local obsolète. Consultez le
[guide de configuration MCP de VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pour connaître les emplacements actuels et les détails de compatibilité.

Si votre offre APIM nécessite une clé d'abonnement, configurez
**Ocp-Apim-Subscription-Key**. Ce mécanisme d'accès spécifique à APIM n'est pas un
jeton porteur OAuth. Fournissez la clé sans préfixe `Bearer` et ne la stockez pas
dans un fichier de configuration partagé. La configuration native peut faire référence à une
variable d'environnement :

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

Définissez `APIM_KEY` dans l'environnement accessible à l'hôte Copilot. Pour un
déploiement MCP protégé par OAuth, suivez les
[recommandations de sécurité MCP d'APIM](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
et la [spécification d'autorisation MCP actuelle](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) ;
une clé d'abonnement ne remplace pas l'autorisation de l'utilisateur.

Les captures d'écran APIM liées montrent une configuration antérieure gérée par l'éditeur et peuvent ne pas
correspondre à l'interface Copilot actuelle. Les étapes de l'interface VS Code et le point de terminaison distant n'ont pas
été testés dans cette leçon.

### Utiliser le mode Agent

Après avoir ajouté le serveur via un emplacement Copilot natif, ouvrez le mode Agent
et vérifiez si ses outils sont répertoriés. L'interface actuelle peut différer des
captures d'écran liées, qui montrent un flux de configuration antérieur.

Une icône Outils devrait apparaître comme ci-dessous, avec la liste des outils exposés par votre serveur :

![Outils du serveur](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Cliquez sur l'icône des outils ; une liste d'outils semblable à celle-ci devrait s'afficher :

    ![Outils](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Saisissez une invite dans la conversation pour appeler l'outil. Par exemple, si vous avez sélectionné un outil permettant d'obtenir des informations sur une commande, vous pouvez interroger l'agent au sujet d'une commande. Voici un exemple d'invite :

    ```text
    get information from order 2
    ```

    Une icône d'outil vous sera alors présentée et vous invitera à lancer l'appel. Sélectionnez-la pour continuer l'exécution de l'outil ; vous devriez voir un résultat semblable à celui-ci :

    ![Résultat de l'invite](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **ce que vous voyez ci-dessus dépend des outils que vous avez configurés, mais l'idée est d'obtenir une réponse textuelle comme celle présentée ci-dessus**

## Vérifier et résoudre les problèmes

Pour un outil de consultation de commande en lecture seule, attendez-vous à recevoir une réponse pour une commande que l'appelant est
autorisé à consulter, ou une erreur explicite si elle n'existe pas. La réponse exacte
dépend du système principal ; il n'est pas garanti que l'ID de commande d'exemple existe.
Si le serveur n'apparaît pas dans VS Code, vérifiez l'URL et la configuration en vous référant au
[guide de configuration MCP de VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Si une requête est rejetée, vérifiez l'abonnement APIM et la stratégie d'autorisation ;
ne collez jamais de clés dans des fichiers suivis par le contrôle de code source. Si la découverte échoue, vérifiez
la version de protocole prise en charge par la passerelle déployée au lieu de supposer qu'un point de terminaison
HTTP est à jour.

## Résumé

La passerelle expose certaines opérations d'API en tant qu'outils et applique les stratégies
configurées. La sélection, l'autorisation et la limitation de débit sont des décisions distinctes.
Supprimez toutes les ressources créées pour cet exercice lorsqu'elles ne sont plus nécessaires, conformément
aux politiques de nettoyage et de conservation de votre organisation.


## Références

Voici comment en savoir plus :

- [Tutoriel sur Azure API Management et MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Exemple Python : sécuriser des serveurs MCP distants à l'aide d'Azure API Management (expérimental)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Atelier sur l'autorisation des clients MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Utiliser l'extension Azure API Management pour VS Code afin d'importer et de gérer des API](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Inscrire et découvrir des serveurs MCP distants dans Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [Passerelle d'IA](https://github.com/Azure-Samples/AI-Gateway) Excellent dépôt présentant de nombreuses fonctionnalités d'IA avec Azure API Management
- [Ateliers sur les passerelles d'IA](https://azure-samples.github.io/AI-Gateway/)  Comprend des ateliers utilisant le portail Azure, un excellent moyen de commencer à évaluer les fonctionnalités d'IA.

## Étape suivante

- Cas facultatif précédent : [Azure DevOps et YouTube](./UpdateADOItemsFromYT.md)
- Prochain cas facultatif : [Publication sur les réseaux sociaux](./publora-social-publishing.md)
- Retour à : [Aperçu des études de cas](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->