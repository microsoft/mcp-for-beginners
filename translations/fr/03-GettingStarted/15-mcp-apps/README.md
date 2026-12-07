# MCP Apps

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** Avancé ; facultatif. **Durée estimée :** 60–120 minutes, hors
configuration. **Prérequis :** Créez et testez un serveur dans le
[parcours d’apprentissage principal](../README.md#your-learning-path).

**Parcours facultatif :** Explorez
[l’élicitation MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) ou
revenez au [parcours d’apprentissage](../README.md#your-learning-path).

MCP Apps permet à un serveur de fournir une interface interactive en plus du
résultat d’un outil. Un hôte compatible peut afficher cette interface, afin qu’un apprenant puisse travailler
avec le résultat sans créer une interface frontend distincte.

## Vue d’ensemble

Cette leçon présente l’extension MCP Apps et montre comment créer et
essayer une application simple dans un hôte compatible.

## Objectifs d’apprentissage

Pour l’exemple TypeScript complet dans `code/typescript/my-app`, exécutez
`npm ci`, puis `npm test` depuis ce répertoire. Le test crée l’interface utilisateur
et utilise un client SDK officiel sur stdio pour appeler chaque outil et lire chaque
ressource. Les exemples utilisent le SDK modulaire 2.4.0, l’extension MCP Apps 2.0.4,
et le protocole `2026-07-28`.

À la fin de cette leçon, vous serez capable de :

- Expliquer ce que sont les MCP Apps.
- Savoir quand utiliser MCP Apps.
- Créer et intégrer vos propres MCP Apps.

## MCP Apps : comment ça marche ?

L’idée des MCP Apps est de fournir une réponse qui constitue essentiellement un composant à afficher. Un tel composant peut comporter des éléments visuels et de l’interactivité, par exemple des clics sur des boutons, la saisie de l’utilisateur, etc. Commençons par le côté serveur et notre serveur MCP. Pour créer un composant MCP App, vous devez créer un outil, mais aussi la ressource de l’application. Ces deux parties sont reliées par un resourceUri.
Les extraits ci-dessous illustrent les éléments ; consultez
[l’exemple complet](./code/typescript/README.md) pour obtenir tous les imports, les enregistrements
de ressources et les instructions de démarrage.

Voici un exemple. Essayons de visualiser ce qui est impliqué et le rôle de chaque élément :

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Ce visuel décrit l’architecture de création d’un composant et de sa logique.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Register tools: registerAppTool()"]
    C["Register component resource: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Parent Web Page]
    H[Host application]
    IFRAME[IFrame container]
    H -->|Inject MCP App UI| IFRAME
  end

  subgraph Frontend[Frontend: MCP App inside IFrame]
    UI["User interface: mcp-app.html"]
    EH["Event handlers: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Click triggers server tool call| T
  T -->|Tool result data| EH
  EH -->|Send message to parent page| H
```

Décrivons ensuite les responsabilités respectives du backend et du frontend.

### Le backend

Nous devons accomplir deux choses ici :

- Enregistrer les outils avec lesquels nous voulons interagir.
- Définir le composant.

**Enregistrement de l’outil**

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

Le code précédent décrit le comportement : il expose un outil appelé `get-time`. Il ne prend aucune entrée, mais produit l’heure actuelle. Nous pouvons définir un `inputSchema` pour les outils qui doivent accepter une saisie utilisateur.

**Enregistrement du composant**

Dans le même fichier, nous devons également enregistrer le composant :

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Register the resource, which returns the bundled HTML/JavaScript for the UI.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

Remarquez que nous mentionnons `resourceUri` pour relier le composant à ses outils. Le callback, qui charge le fichier d’interface utilisateur et renvoie le composant, est également intéressant.

### Le frontend du composant

Comme pour le backend, il y a deux éléments ici :

- Un frontend écrit en HTML pur.
- Du code qui gère les événements et les actions à exécuter, par exemple appeler des outils ou envoyer des messages à la fenêtre parente.

**Interface utilisateur**

Examinons l’interface utilisateur.

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

**Connexion des événements**

La dernière étape consiste à connecter les événements. Cela signifie que nous identifions les éléments de notre interface utilisateur qui nécessitent des gestionnaires d’événements et les actions à effectuer lorsque des événements sont déclenchés :

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Get element references
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Create app instance
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Handle tool results from the server. Set before `app.connect()` to avoid
// missing the initial tool result.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Wire up button click
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` lets the UI request fresh data from the server
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Connect to host
app.connect();
```

Comme vous pouvez le voir ci-dessus, il s’agit de code classique permettant de connecter des éléments DOM à des événements. Il convient de souligner l’appel à `callServerTool`, qui finit par appeler un outil sur le backend.

## Hôtes compatibles et non compatibles avec MCP Apps

MCP Apps est une extension facultative et stable nommée `io.modelcontextprotocol/ui`.
Un hôte qui la prend en charge annonce l’extension dans
`io.modelcontextprotocol/clientCapabilities` pour chaque requête. La
[présentation des extensions](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
indique qu’une extension non mentionnée doit être considérée comme non prise en charge et qu’un serveur proposant
des outils enrichis par une interface utilisateur doit tout de même renvoyer un contenu textuel pertinent aux clients qui
ne prennent pas en charge l’extension d’interface utilisateur.

| Étape | Hôte qui annonce `io.modelcontextprotocol/ui` | Hôte sans l’extension |
| --- | --- | --- |
| Liste des outils | Lit `_meta.ui.resourceUri` et peut précharger la ressource `ui://`. | Voit un outil ordinaire et n’utilise pas les métadonnées d’interface utilisateur. |
| Appel d’un outil | Affiche la ressource d’interface utilisateur, généralement dans une iframe isolée qui applique `_meta.ui.csp`, et lui transmet le résultat. | Affiche uniquement `content` de l’outil, par exemple la chaîne indiquant l’heure renvoyée par `get-time`. |
| Actions de suivi | L’application appelle `callServerTool()` par l’intermédiaire de l’hôte. | Le modèle ou l’utilisateur appelle directement les outils. |
| Ce que le serveur peut supposer | Uniquement que l’extension a été annoncée. L’hôte peut tout de même décider de ne pas afficher l’interface. | Rien concernant l’affichage. Le résultat textuel doit se suffire à lui-même. |

Chaque outil de l’exemple de cette leçon renvoie un résultat textuel ; il fonctionne donc toujours dans
un hôte qui ne peut pas afficher l’interface. Le
[test du serveur](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) de l’exemple utilise un client SDK standard
qui n’annonce pas l’extension d’interface utilisateur, appelle chaque outil et vérifie le texte
de chaque résultat. En pratique, ne placez pas d’informations uniquement dans l’interface et
ne considérez pas la prise en charge du protocole `2026-07-28` comme une prise en charge de MCP Apps ; vérifiez plutôt
l’extension annoncée.

## Gestion de la saisie utilisateur

Jusqu’à présent, nous avons vu un composant avec un bouton qui appelle un outil lorsqu’on clique dessus. Voyons si nous pouvons ajouter d’autres éléments d’interface, comme un champ de saisie, et envoyer des arguments à un outil. Implémentons une fonctionnalité de FAQ. Voici comment elle devrait fonctionner :

- Il devrait y avoir un bouton et un champ de saisie dans lequel l’utilisateur entre un mot-clé de recherche, par exemple « Livraison ». Cela devrait appeler un outil sur le backend qui effectue une recherche dans les données de la FAQ.
- Un outil qui prend en charge la recherche dans la FAQ mentionnée.

Commençons par ajouter la prise en charge nécessaire au backend :

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

Nous voyons ici comment renseigner `inputSchema` et lui attribuer un schéma `zod` comme suit :

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

Dans le schéma ci-dessus, nous déclarons un paramètre d’entrée appelé `query`, qui est facultatif et dont la valeur par défaut est « shipping ».

D’accord, passons à *mcp-app.html* pour voir quelle interface nous devons créer :

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Le libellé visible identifie le champ de saisie. Ensuite, connectez les événements dans
*mcp-app.ts* :

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

Dans le code ci-dessus, nous :

- Créons des références vers les éléments interactifs de l’interface utilisateur.
- Gérons un clic sur un bouton pour récupérer la valeur du champ de saisie et appelons également `app.callServerTool()` avec `name` et `arguments`, ce dernier transmettant `query` comme valeur.

Lorsque vous appelez `callServerTool`, cela envoie un message à la fenêtre parente, qui finit par appeler le serveur MCP.

### Essayez

En essayant ceci, nous devrions maintenant voir ce qui suit :
Ces images illustrent l’exemple ; les interfaces des hôtes peuvent différer.

![Champ de recherche de la FAQ avec une réponse en cours de chargement et le bouton Get FAQ Response](../../../../translated_images/fr/faq.f78abe6b2cc68c83.webp)

et voici le résultat lorsque nous essayons avec une saisie comme « warranty »

![Recherche sur la garantie affichant une réponse indiquant une garantie d’un an et l’heure du serveur](../../../../translated_images/fr/faq-input.3e276f1c3d7e061e.webp)

Pour exécuter ce code, rendez-vous dans la [section Code](./code/README.md)

## Tests dans Visual Studio Code

Une fois le serveur d’exemple démarré, sélectionnez **Copilot** comme cible de session
de VS Code. Exécutez **MCP: Add Server**, choisissez **HTTP** et saisissez
`http://127.0.0.1:3001/mcp`. Nommez le serveur, puis choisissez **Global** >
**Copilot Global**. Examinez les éventuelles demandes de confiance avant de les accepter. Consultez la
[référence de configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pour connaître les autres destinations de configuration.

Demandez à l’hôte d’utiliser `get-faq` et examinez les détails de l’appel d’outil. Le choix du modèle et
l’interface de l’hôte peuvent varier :

![VS Code demande l’autorisation d’exécuter l’outil Search FAQ.](../../../../translated_images/fr/vscode-run.16cbab9436499f32.webp)

Par exemple, l’hôte peut afficher l’interface FAQ :

![Interface FAQ dans VS Code affichant une réponse concernant la garantie.](../../../../translated_images/fr/vscode-ui.f2771dcfce25ca0f.webp)

## Exercice

Créez un jeu de pierre-feuille-ciseaux. Il doit comporter les éléments suivants :

Interface utilisateur :

- une liste déroulante avec des options
- un bouton pour soumettre un choix
- une étiquette indiquant qui a choisi quoi et qui a gagné

Serveur :

- doit disposer d’un outil pierre-feuille-ciseaux qui prend « choice » en entrée. Il doit également afficher le choix de l’ordinateur et déterminer le gagnant

## Solution

[Solution](./assignment/README.md)

## Résumé

MCP Apps permet à un serveur de proposer une interface avec ses données. Un hôte peut
afficher l’interface dans un iframe et relayer ses messages au serveur.
Les bibliothèques JavaScript et React facilitent la gestion de cette communication.

## Points clés à retenir

Voici ce que vous avez appris :

- MCP Apps est une nouvelle norme qui peut être utile lorsque vous souhaitez proposer à la fois des données et des fonctionnalités d’interface utilisateur.
- Les hôtes peuvent isoler les interfaces des applications dans un iframe. L’isolation seule ne
  dispense pas d’examiner l’application, ses autorisations et les contrôles de sécurité de l’hôte.

## Vérifiez votre compréhension

Le fait de placer une application dans un iframe suffit-il à pouvoir lui faire confiance ? Non. Examinez
également l’application, les autorisations, la gestion des messages et les contrôles de sécurité de l’hôte.

## Étape suivante

Retournez au [parcours d’apprentissage](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->