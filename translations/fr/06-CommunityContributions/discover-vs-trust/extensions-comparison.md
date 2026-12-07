# Comparer les compétences, les fiches serveur et les événements

> Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Les compétences, les fiches serveur et les événements sont des extensions MCP officielles. Les trois sont
en **bêta** : « L'utilisation réelle est bienvenue. Les changements incompatibles sont documentés. » Chacune
peut facilement être confondue avec autre chose, et aucune ne donne l'autorisation
de faire quoi que ce soit. Cette page explique ce que chacune normalise, comment son flux
fonctionne et ce que cela ne prouve pas.

Imaginez un hôtel. Une compétence est une procédure imprimée que la réception vous remet,
marquée du sceau de la réception qui vous l'a donnée. Une fiche serveur est l'enseigne à
l'entrée. Un événement, c'est la réception qui vous téléphone dans votre chambre à l'arrivée d'un colis. Vous
liriez la procédure avant de la suivre, vérifieriez que l'enseigne correspond à la personne à
la réception, et décideriez quand même vous-même si vous descendez chercher le colis.

Les extensions sont désactivées par défaut. Un serveur annonce une extension dans
`server/discover`, et un client ne l'utilise qu'après avoir choisi de l'activer et vu cette
annonce. Le SDK Python épinglé par cet atelier, `mcp==2.3.0`, ne prend en charge aucune
des trois extensions : une recherche dans son code source ne trouve ni `skills/list`,
`skills/get`, `events/list`, `events/poll`, ni `server-card`. C'est pourquoi la
seule partie exécutable de cette page est l'option facultative des fiches serveur, que l'atelier
implémente manuellement.

## En un coup d'œil

| | Compétences | Fiches serveur | Événements |
| --- | --- | --- | --- |
| **Extension** | `io.modelcontextprotocol/skills` | Fiche serveur MCP, type de média `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Étape** | Bêta, destination pas encore indiquée | Bêta, destination pas encore indiquée | Bêta, destination pas encore indiquée |
| **Depuis quand la page des extensions affiche la mention bêta** | 2026-10-29 (la spécification est également passée à `specification/beta/` ce jour-là) | 2026-10-29 | 2026-11-20 (la spécification a été ajoutée en bêta le 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), finalisée. Ouverte le 2026-04-23, fusionnée le 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), finalisée. Ouverte le 2026-01-21, fusionnée le 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), finalisée. Ouverte le 2026-10-05, fusionnée le 2026-11-19. |
| **Ce qu'elle normalise** | La mise à disposition des compétences d'agent via MCP : `skills/list`, `skills/get`, `resources/directory/read` facultatif, et une entrée de compétence avec frontmatter et un manifeste d'empreintes de fichiers. Les fichiers sont lus avec `resources/read`. | Un document JSON qui décrit l'identité et les détails de connexion d'un serveur avant la connexion, trouvé par l'intermédiaire d'un catalogue d'IA à `/.well-known/ai-catalog.json` | L'abonnement aux événements d'un système amont avec des arguments : `events/list`, puis livraison par interrogation (`events/poll`), envoi (`events/stream`) ou webhook (`events/subscribe`) avec un curseur reprenable |
| **Qui la fournit** | Un serveur MCP auquel vous êtes connecté, via votre connexion MCP | L'opérateur du serveur, sur une origine HTTP. Un catalogue peut pointer vers des fiches sur d'autres domaines. | Un serveur MCP connecté qui fait le pont avec un système amont, comme la messagerie ou les incidents |
| **Quand vous la consultez** | Après que `server/discover` a annoncé l'extension, lorsque l'hôte établit sa liste de compétences ou que le modèle ou l'utilisateur sélectionne une compétence | Avant de vous connecter à un serveur HTTP distant, par exemple pour configurer la connexion | Après que `server/discover` a annoncé l'extension, au moment de l'abonnement et à chaque réception d'un événement |
| **Ce qu'elle ne prouve pas** | Que la compétence est sûre ou qu'elle a été écrite par la personne que vous pensez. Les empreintes prouvent que le fichier correspond à l'entrée, mais pas que l'un ou l'autre est digne de confiance. Le nom d'une compétence ne prouve ni son auteur ni son approbation. | Rien d'officiel. Les clients NE DOIVENT PAS considérer le contenu d'une fiche comme faisant autorité pour les décisions de sécurité ou de contrôle d'accès. La prise en charge des extensions peut varier selon l'utilisateur. Une fiche ne répertorie aucun outil. | Que la charge utile est véridique ou sûre. Les charges utiles ne sont pas fiables, tout comme les résultats d'outils. La réception d'un événement n'autorise jamais l'agent à agir. |
| **À ne pas confondre avec** | Les compétences propres à un fournisseur, comme les [compétences des agents Microsoft Foundry (préversion)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), que vous créez et versionnez dans ce produit. Les compétences du système de fichiers local, qu'un hôte NE DOIT PAS laisser une compétence fournie par MCP imiter. Un outil, qui s'exécute sur le serveur au lieu de donner des instructions au modèle. | Une entrée de registre `server.json`, qu'un éditeur soumet au registre MCP dans un espace de noms authentifié. `server/discover`, qui est en temps réel et propre à chaque connexion. Un catalogue propre à chaque utilisateur des outils que vous êtes autorisé à appeler. | `notifications/tools/list_changed` et le reste de la famille `list_changed`, qui indiquent uniquement qu'une liste a changé et ne transportent ni arguments, ni charge utile, ni curseur. `notifications/resources/updated`. Les tâches, qui suivent une opération démarrée par le client lui-même. |
| **Prise en charge dans `mcp==2.3.0`** | Aucune | Aucune. Cet atelier récupère et valide les fiches à l'aide de son propre code. | Aucune |
| **Dans cet atelier** | Présentées à titre de comparaison, non exécutées | L'[option bêta](README.md#elective-check-a-server-card-against-serverdiscover) | Présentés à titre de comparaison, non exécutés |

Pour voir côte à côte l'entrée du registre, la fiche serveur, `server/discover` et `tools/list`,
consultez
[Quatre façons de découvrir un serveur](README.md#four-ways-to-learn-about-a-server).

## Découverte de compétences liée à l'origine

L'identité d'une compétence est la paire formée par le nom que l'hôte donne au serveur qui l'a fournie
et l'URI de la compétence. Deux serveurs peuvent tous deux fournir
`skill://refunds/SKILL.md`, et il s'agit de deux compétences sans lien entre elles.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. Le serveur déclare `resources` et `io.modelcontextprotocol/skills` dans
   `server/discover`. Les clients n'appellent `skills/list` et `skills/get` qu'après
   avoir vu cette déclaration.
2. `skills/list` renvoie le frontmatter de chaque compétence et un manifeste complet de
   ses fichiers avec leurs empreintes SHA-256 et leurs tailles. Lorsque l'hôte ne dispose que d'une URI,
   `skills/get` renvoie cette entrée uniquement. Une URI inconnue renvoie `-32602`.
3. Lorsque l'hôte lit un fichier répertorié, il DOIT vérifier sa taille et son empreinte, et
   NE DOIT PAS utiliser un contenu qui ne correspond pas. Il DOIT également comparer le
   frontmatter de `SKILL.md` avec l'entrée.
4. Les hôtes DOIVENT associer le contenu des compétences à son serveur d'origine au moment où il
   entre dans le contexte du modèle, et DOIVENT identifier les serveurs par un nom attribué par l'hôte,
   et non par `serverInfo.name`.
5. Si un hôte conserve une approbation, il DOIT l'associer à chaque `uri` et
   `digest` de l'entrée. Si l'ensemble diffère, l'approbation est révoquée, et
   l'hôte DOIT demander une nouvelle approbation avant le chargement ou l'exécution.

La découverte ne vaut pas autorisation. Les hôtes DOIVENT traiter le contenu des compétences comme des données non fiables
et NE DOIVENT PAS lui accorder une autorité supérieure à celle des autres éléments du contexte. L'exécution de code
côté hôte et le champ `allowed-tools` nécessitent une approbation explicite pour chaque compétence. La
spécification permet aux hôtes de soumettre le chargement lui-même à une approbation ; dans cet atelier,
nous choisissons de le faire, et de demander une nouvelle approbation à chaque modification du manifeste.

L'[option consacrée aux compétences](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
teste chaque étape numérotée à partir d'instantanés enregistrés dans
`SkillsElectiveTests` dans
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
Cet atelier ne comporte aucun serveur `skills/list` actif.

## Récupération publique des fiches serveur

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. Les clients qui effectuent une découverte au niveau du domaine DEVRAIENT essayer
   `/.well-known/ai-catalog.json`.
2. Une entrée de fiche serveur comporte un `identifier`, un `type` de
   `application/mcp-server-card+json`, et exactement l'un de `url` ou `data`.
3. Un client DEVRAIT envoyer `Accept: application/mcp-server-card+json` lorsqu'il
   reçoit la fiche. Un serveur PEUT héberger sa fiche à
   `<streamable-http-url>/server-card`.
4. En production, les fiches hébergées DOIVENT utiliser HTTPS. HTTP est réservé au développement local,
   c'est pourquoi l'option facultative reste sur `127.0.0.1`.
5. Les clients DEVRAIENT vérifier les déclarations d'une fiche par rapport à la connexion active et
   privilégier les valeurs d'exécution en cas de désaccord. Les clients NE DOIVENT PAS considérer le contenu d'une fiche
   comme faisant autorité pour les décisions de sécurité ou de contrôle d'accès.

La découverte ne vaut pas autorisation. Une fiche est une description publique communiquée à l'avance. Elle
ne répertorie pas les outils, n'est pas propre à un utilisateur et la prise en charge des extensions est
négociée dans `server/discover`.

## Livraison des événements amont

Cette séquence montre la livraison par interrogation. L'envoi et le webhook fournissent la même
structure d'occurrence.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. Un client NE DOIT PAS envoyer de requêtes `events/*` à un serveur qui n'a pas
   annoncé l'extension.
2. `events/list` décrit chaque type d'événement. Le client s'abonne avec un nom
   et des arguments, et un curseur `null` signifie « commencer maintenant ».
3. Chaque occurrence est `{eventId, name, timestamp, data, cursor}`. Le client
   enregistre le curseur et reprend à partir de celui-ci.
4. `truncated: true` signifie que des événements ont peut-être été ignorés. Les clients DEVRAIENT le traiter
   comme une lacune et enregistrer le nouveau curseur.
5. Les charges utiles DOIVENT être traitées avec la même prudence que les résultats d'outils, et
   les clients DEVRAIENT les assainir ou les mettre en bac à sable avant de les transmettre à un modèle.

La découverte ne vaut pas autorisation. La réception d'un événement n'autorise pas l'agent à
agir. Ses appels d'outils ultérieurs passent par le mécanisme d'autorisation MCP habituel et, dans un
hôte comme celui de cet atelier, par le même contrôle d'approbation des outils.

> [!NOTE]
> Ces trois flux sont en bêta et facultatifs. Vous n'en avez pas besoin pour terminer
> l'atelier. Consultez la [page des extensions](https://modelcontextprotocol.io/extensions/overview)
> pour connaître l'étape actuelle avant de vous appuyer sur l'une d'elles.

## Provenance des sources

Étapes et dates des étapes :

- [Page des extensions](https://modelcontextprotocol.io/extensions/overview),
  source de chaque étiquette d'étape et de la description de la bêta. Son historique dans
  `modelcontextprotocol/modelcontextprotocol` indique la date des étiquettes :
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, compétences et fiches
  serveur) et `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, événements).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  « Déplacer la spécification des compétences vers specification/beta/ (SEP-3392) »,
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  « Ajouter la spécification de l'extension Events en bêta », 2026-11-19.
- Les dates des demandes de fusion SEP proviennent de GitHub :
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  et [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Flux et règles :

- Compétences :
  [présentation générale](https://modelcontextprotocol.io/extensions/skills/overview) et
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (négociation des capacités L35-67, URI des compétences L196-205, intégrité L476-512,
  considérations de sécurité L921-958).
- Fiches serveur :
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) et
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI bien connue L20-31, entrées de catalogue L33-43, flux client L102-126,
  cohérence L146-179, emplacement d'hébergement L181-200, sécurité du transport
  L287-290).
- Événements :
  [présentation générale](https://modelcontextprotocol.io/extensions/events/overview) et
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (introduction L11-17, solution de repli L78, curseur d'interrogation L281, lacunes L689,
  charges utiles non fiables L823-831, autorisation L837-843).
- Compétences de fournisseurs :
  [Utiliser des compétences avec les agents Microsoft Foundry (préversion)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Il n'est PAS VÉRIFIÉ que cette fonctionnalité puisse utiliser les compétences fournies par MCP.
- Prise en charge du SDK : une recherche dans le paquet `mcp==2.3.0` installé pour les noms de méthodes
  et les identifiants d'extension ci-dessus n'a renvoyé aucun résultat.

Retourner à l'[atelier](README.md) ou aux [contributions de la communauté](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->