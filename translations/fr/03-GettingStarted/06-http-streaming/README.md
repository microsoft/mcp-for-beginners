# HTTP diffusable avec le Model Context Protocol (MCP)

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** débutant. **Durée estimée :** 45 à 90 minutes, hors configuration.
**Prérequis :** [Le transport stdio](../05-stdio-server/README.md) et
une connaissance de base de HTTP.

**Parcours :** [Précédent : transport stdio](../05-stdio-server/README.md) |
[Suivant : MCP Inspector](../13-mcp-inspector/README.md).

Cette leçon présente le streaming avec HTTP diffusable. Les exemples locaux utilisent
HTTP sur l'interface de bouclage ; un déploiement distant nécessite HTTPS ainsi qu'une autorisation
et des contrôles réseau adaptés. Vous découvrirez les transports, les notifications de progression et
la migration depuis l'ancien transport HTTP+SSE.

## Ce que vous apprendrez

- Choisir entre stdio et HTTP diffusable pour un déploiement.
- Expliquer les notifications de progression associées à une requête.
- Exécuter un exemple HTTP local et identifier les contrôles requis pour un déploiement distant.

> [!NOTE]
> Les solutions incluses dans le dépôt ciblent la **spécification MCP `2026-07-28`**.
> Les requêtes HTTP diffusables actuelles sont des requêtes POST autonomes
> avec les en-têtes `MCP-Protocol-Version` et `Mcp-Method`, ainsi que
> `Mcp-Name` lorsque nécessaire. Consultez
> [Nouveautés de MCP : spécification du 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> avant d'utiliser ces exemples dans une nouvelle implémentation.

## Mécanismes de transport et streaming dans MCP

Cette section explore les différents mécanismes de transport disponibles dans MCP et leur rôle pour permettre des communications en temps réel entre les clients et les serveurs grâce au streaming.

### Qu'est-ce qu'un mécanisme de transport ?

Un mécanisme de transport définit la manière dont les données sont échangées entre le client et le serveur. MCP prend en charge plusieurs types de transport pour répondre à différents environnements et besoins :

- **stdio** : entrée/sortie standard, adaptée aux outils locaux et en ligne de commande. Simple, mais inadaptée au Web ou au cloud.
- **HTTP+SSE** : ancien transport distant, obsolète dans MCP `2025-03-26`
    et remplacé par HTTP diffusable. Ne l'utilisez pas pour de nouvelles implémentations.
- **HTTP diffusable** : transport moderne de streaming basé sur HTTP, prenant en charge les notifications et offrant une meilleure évolutivité. Recommandé pour la plupart des scénarios de production et cloud.

### Tableau comparatif

Consultez le tableau comparatif ci-dessous pour comprendre les différences entre ces mécanismes de transport :

| Transport | État | Notifications | Utilisation typique |
|---|---|---|---|
| stdio | Actuel | Oui | Sous-processus locaux |
| HTTP+SSE | Obsolète | Oui | Anciennes implémentations distantes |
| HTTP diffusable | Actuel | Oui | Serveurs distants et cloud |

> **Conseil :** Le choix du transport a une incidence sur les performances, l'évolutivité et l'expérience utilisateur. **HTTP diffusable** est recommandé pour les applications modernes, évolutives et prêtes pour le cloud.

Les transports standards sont stdio et HTTP diffusable. HTTP+SSE n'apparaît que dans
les anciens exemples.

## Streaming : concepts et motivations

Comprendre les concepts fondamentaux et les motivations du streaming est essentiel pour mettre en œuvre des systèmes de communication en temps réel efficaces.

Le **streaming** est une technique de programmation réseau qui permet d'envoyer et de recevoir des données sous forme de petits blocs faciles à gérer, ou sous forme d'une séquence d'événements, au lieu d'attendre qu'une réponse complète soit prête. C'est particulièrement utile pour :

- Les fichiers ou ensembles de données volumineux.
- Les mises à jour en temps réel (par exemple, les discussions ou les barres de progression).
- Les calculs de longue durée pour lesquels vous souhaitez tenir l'utilisateur informé.

Voici ce qu'il faut savoir sur le streaming dans les grandes lignes :

- Les données sont transmises progressivement et non en une seule fois.
- Le client peut traiter les données dès leur arrivée.
- Cela réduit la latence perçue et améliore l'expérience utilisateur.

### Pourquoi utiliser le streaming ?

Voici les raisons d'utiliser le streaming :

- Les utilisateurs reçoivent un retour immédiatement, et pas seulement à la fin.
- Il permet de créer des applications en temps réel et des interfaces réactives.
- Il utilise plus efficacement les ressources réseau et de calcul.

### Exemple : streaming HTTP générique et MCP actuel

L'exemple Python utilise MCP actuel. La courte comparaison Java WebFlux
ci-dessous porte sur HTTP générique, **et non sur une implémentation MCP** : son point de terminaison GET
ne met en œuvre ni la découverte, ni les outils, ni les métadonnées de requête. Pour des
implémentations Java MCP actuelles complètes, utilisez le [guide du serveur et du client](solution/java/README.md),
qui signale la progression pendant un appel d'outil `calculate`.

#### Python

**Serveur (Python, avec l'application HTTP officielle de MCP) :**

```python
"""Stateless MCP Streamable HTTP with request-scoped progress."""

import asyncio

from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.transport_security import TransportSecuritySettings

mcp = MCPServer("File processing")
security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}


app = mcp.streamable_http_app(
    stateless_http=True, transport_security=security, host="127.0.0.1",
)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
```

**Client (Python, avec le client MCP officiel) :**

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

Le serveur envoie trois notifications de progression avant de renvoyer un résultat
d'outil complet. Le SDK gère le flux de réponse POST et associe la progression
au rappel de l'appel. Aucun `requests` ni dépendance FastAPI n'est nécessaire.

#### Java

**Serveur (Java, avec Spring Boot et Server-Sent Events) :**

```java
@RestController
public class CalculatorController {

    @GetMapping(value = "/calculate", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public Flux<ServerSentEvent<String>> calculate(@RequestParam double a,
                                                   @RequestParam double b,
                                                   @RequestParam String op) {
        
        double result;
        switch (op) {
            case "add": result = a + b; break;
            case "sub": result = a - b; break;
            case "mul": result = a * b; break;
            case "div": result = b != 0 ? a / b : Double.NaN; break;
            default: result = Double.NaN;
        }

        return Flux.<ServerSentEvent<String>>just(
                    ServerSentEvent.<String>builder()
                        .event("info")
                        .data("Calculating: " + a + " " + op + " " + b)
                        .build(),
                    ServerSentEvent.<String>builder()
                        .event("result")
                        .data(String.valueOf(result))
                        .build()
                )
                .delayElements(Duration.ofSeconds(1));
    }
}
```

**Client (Java, avec Spring WebFlux WebClient) :**

```java
@SpringBootApplication
public class CalculatorClientApplication implements CommandLineRunner {

    private final WebClient client = WebClient.builder()
            .baseUrl("http://localhost:8080")
            .build();

    @Override
    public void run(String... args) {
        client.get()
                .uri(uriBuilder -> uriBuilder
                        .path("/calculate")
                        .queryParam("a", 7)
                        .queryParam("b", 5)
                        .queryParam("op", "mul")
                        .build())
                .accept(MediaType.TEXT_EVENT_STREAM)
                .retrieve()
                .bodyToFlux(String.class)
                .doOnNext(System.out::println)
                .blockLast();
    }
}
```

**Notes sur l'implémentation Java :**

- Utilise la pile réactive de Spring Boot avec `Flux` pour le streaming
- `ServerSentEvent` fournit un streaming d'événements structuré avec des types d'événements
- `WebClient` avec `bodyToFlux()` permet une consommation réactive du flux
- `delayElements()` simule le temps de traitement entre les événements
- Les événements peuvent avoir des types (`info`, `result`) pour faciliter leur traitement par le client

### Comparaison : streaming classique et streaming MCP

Les différences entre le fonctionnement du streaming de manière « classique » et son fonctionnement dans MCP peuvent être représentées ainsi :

| Fonctionnalité         | Streaming HTTP classique       | Streaming MCP (notifications)     |
|------------------------|-------------------------------|-------------------------------------|
| Réponse principale     | Segmentée                      | Unique, à la fin                    |
| Mises à jour de progression | Envoyées sous forme de blocs de données | Envoyées sous forme de notifications |
| Exigences côté client  | Doit traiter le flux           | Rappel de progression du SDK par appel |
| Cas d'utilisation      | Fichiers volumineux, flux de jetons IA | Progression associée à une requête |

### Recommandations

Choisissez entre un point de terminaison HTTP générique, comme la comparaison Java `/calculate`,
et MCP en fonction du contrat client. Un point de terminaison générique peut convenir
aux flux de données simples ; les notifications de progression MCP permettent de signaler l'état
des appels d'outils de longue durée tout en séparant le résultat final.

## Streaming dans MCP

Dans MCP, la réponse finale de l'outil reste un résultat JSON-RPC complet.
Pendant l'exécution d'une requête, son flux de réponse peut transporter des
messages `notifications/progress` associés au jeton de progression de cette requête.

### Fonctionnement

Le résultat principal est toujours envoyé sous la forme d'une réponse unique. Toutefois, des notifications peuvent être envoyées sous forme de messages distincts pendant le traitement et ainsi informer le client en temps réel. Le client doit pouvoir traiter et afficher ces notifications.

### Exercice : consommer la progression associée à une requête

Démarrez le [serveur Python local](./solution/python/README.md). Ce client
utilise l'outil `process_files` inclus dans le dépôt, sans supposer qu'un service
hébergé externe prend en charge la spécification actuelle. Aucune donnée ne quitte l'interface de bouclage.

Avec CPython 3.13.17 et un environnement virtuel activé, installez le SDK :

```sh
python -m pip install "mcp==2.3.0"
```

Enregistrez ce contenu sous `progress_client.py` et exécutez `python progress_client.py` :

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

Attendez-vous à recevoir trois mises à jour de progression croissantes, suivies du résultat complet du fichier.
Le script vérifie `is_error`, car un outil peut échouer même si HTTP fonctionne.
La progression est liée à cette réponse POST ; aucune session de protocole persistante,
aucun flux GET autonome ni identifiant de session ne sont nécessaires.

## Qu'est-ce qu'une notification ?

Nous avons parlé de « notification » ; qu'est-ce que cela signifie dans le contexte de MCP ?

Une notification est un message JSON-RPC qui ne contient pas de `id` et ne
reçoit aucune réponse. MCP utilise les notifications pour la progression, l'annulation et
d'autres événements à sens unique.

MCP `2026-07-28` n'a ni poignée de main d'initialisation ni
`notifications/initialized`. Le SDK envoie les métadonnées de requête séparément
pour chaque opération.

Voici à quoi ressemble une notification sous forme de message JSON :

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/progress",
  "params": {
    "progressToken": "request-42",
    "progress": 1,
    "total": 3,
    "message": "Processed file 1"
  }
}
```

Le client fournit le jeton de progression dans les métadonnées de la requête initiale.
Utilisez les rappels de progression du SDK plutôt que de créer manuellement des jetons.
La progression n'est pas un canal hors bande : elle est liée à la requête active.
Pour les diagnostics, utilisez stderr avec stdio ou une observabilité structurée telle que
OpenTelemetry, et non la fonctionnalité de journalisation du protocole, désormais obsolète.

## Implémentation des notifications dans MCP

Pour implémenter les notifications dans MCP, vous devez configurer le serveur et le client afin qu'ils gèrent les mises à jour en temps réel. Votre application peut ainsi fournir un retour immédiat aux utilisateurs pendant les opérations de longue durée.

### Côté serveur : envoi de notifications

Commençons par le côté serveur. Dans MCP, vous définissez des outils capables d'envoyer des notifications pendant le traitement des requêtes. Le serveur utilise l'objet de contexte (généralement `ctx`) pour envoyer des messages au client.

#### Python

```python
from mcp.server.mcpserver import Context

@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}
```

L'outil `process_files` signale la progression pendant le traitement des fichiers.
`ctx.report_progress(...)` envoie `notifications/progress` ; il n'utilise pas
le rappel de journalisation obsolète.

Laissez le streaming des réponses HTTP activé pour la progression et fournissez un
`progress_callback` lors de l'appel de l'outil. Le serveur inclus dans le dépôt s'exécute ainsi :

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### .NET

```csharp
using System.ComponentModel;
using ModelContextProtocol;
using ModelContextProtocol.Server;

[McpServerToolType]
public sealed class FileTools
{
    [McpServerTool, Description("A tool that sends progress notifications")]
    public static async Task<string> ProcessFiles(
        string message,
        IProgress<ProgressNotificationValue> progress,
        CancellationToken cancellationToken)
    {
        for (int i = 1; i <= 3; i++)
        {
            progress.Report(new ProgressNotificationValue
            {
                Progress = i,
                Total = 3,
                Message = $"Processing file {i}/3..."
            });
            await Task.Delay(500, cancellationToken);
        }

        return $"Done: {message}";
    }
}
```

Dans cet exemple .NET, l'outil `ProcessFiles` est marqué avec l'attribut `[McpServerTool]` et envoie trois notifications de progression au client pendant le traitement de chaque fichier. Le SDK injecte automatiquement le paramètre `IProgress<ProgressNotificationValue>` (il n'apparaît pas dans le schéma d'entrée de l'outil), et chaque appel à `progress.Report(...)` envoie un message `notifications/progress` au client.

Pour activer les notifications dans votre serveur MCP .NET, veillez à utiliser le transport HTTP diffusable du package `ModelContextProtocol.AspNetCore` :

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Configuration["AllowedHosts"] = "localhost;127.0.0.1;[::1]";
builder.WebHost.UseUrls("http://127.0.0.1:5000");

builder.Services
    .AddMcpServer()
    .WithHttpTransport(options => options.Stateless = true)
    .WithTools<FileTools>();

var app = builder.Build();
app.Use(async (context, next) =>
{
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 &&
        (origin.Count != 1 || !string.Equals(origin[0],
            $"{context.Request.Scheme}://{context.Request.Host}", StringComparison.OrdinalIgnoreCase)))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");
app.Run();
```

### Côté client : réception des notifications

Le client doit implémenter un gestionnaire de messages pour traiter et afficher les notifications au fur et à mesure de leur arrivée.

#### Python

Dans le [client de l'exercice](#exercise-consume-request-scoped-progress),
`show_progress` gère la progression de l'appel. La découverte explicite via le fil installe
les capacités du serveur avant `call_tool` ; le SDK associe les mises à jour
à la requête initiale.

#### .NET

```csharp
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var transport = new HttpClientTransport(new()
{
    Endpoint = new Uri("http://127.0.0.1:5000/mcp")
});

await using var client = await McpClient.CreateAsync(transport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

// Handle progress notifications as they arrive
var progress = new Progress<ProgressNotificationValue>(p =>
    Console.WriteLine($"NOTIFICATION: {p.Progress}/{p.Total} {p.Message}"));

var result = await client.CallToolAsync(
    "process_files",
    new Dictionary<string, object?> { ["message"] = "hello" },
    progress);

Console.WriteLine(result.Content.OfType<TextContentBlock>().First().Text);
```

Dans cet exemple .NET, le client transmet un gestionnaire `IProgress<ProgressNotificationValue>`
à `CallToolAsync`. Le SDK associe un jeton de progression à la requête
et dirige les messages `notifications/progress` correspondants vers ce gestionnaire.
La planification des rappels peut influer sur le moment où la sortie apparaît. Pour les autres types
de notification, vous pouvez enregistrer un gestionnaire avec `client.RegisterNotificationHandler(...)`.

Pour HTTP diffusable, laissez le streaming des réponses activé et fournissez un rappel
de progression pour la requête. Stdio prend également en charge les notifications.

## Notifications de progression et scénarios

Cette section explique le concept des notifications de progression dans MCP, leur importance et leur implémentation avec HTTP diffusable. Vous y trouverez également un exercice pratique pour consolider vos connaissances.

Les notifications de progression sont des messages en temps réel envoyés par le serveur au client pendant les opérations de longue durée. Au lieu d'attendre la fin du processus, le serveur tient le client informé de l'état d'avancement. Cela améliore la transparence et l'expérience utilisateur, et facilite le débogage.

**Exemple :**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Comment implémenter les notifications de progression

Voici comment implémenter les notifications de progression dans MCP :

- **Côté serveur :** utilisez `ctx.report_progress(progress, total, message)`
  à mesure que chaque élément est traité, avant de renvoyer le résultat final.
- **Côté client :** implémentez un gestionnaire de messages qui écoute les notifications et les affiche au fur et à mesure de leur arrivée. Ce gestionnaire distingue les notifications du résultat final.

L'[exercice](#exercise-consume-request-scoped-progress) comprend un client Python complet
ainsi qu'un lien vers son serveur.

## Considérations de sécurité

La sécurité doit être une priorité absolue lors de l'implémentation de tout serveur, surtout avec des transports basés sur HTTP comme HTTP diffusable dans MCP.

Lors de l'implémentation de serveurs MCP avec des transports basés sur HTTP, la sécurité devient une préoccupation majeure qui exige une attention particulière aux multiples vecteurs d'attaque et mécanismes de protection.

### Vue d'ensemble

La sécurité est essentielle lorsque des serveurs MCP sont exposés via HTTP. HTTP diffusable introduit de nouvelles surfaces d'attaque et nécessite une configuration minutieuse.

Voici quelques considérations de sécurité importantes :

- **Validation de l'hôte et de l'origine** : validez l'hôte HTTP et tout en-tête `Origin`
  requis par le transport pour contribuer à se protéger contre le rebinding DNS.
  Les vérifications d'origine ne constituent pas une authentification ; les clients non navigateurs peuvent omettre l'en-tête.
- **Association à l'interface de bouclage** : pour le développement local, associez-vous à une adresse d'interface de bouclage
  telle que `127.0.0.1` plutôt qu'à une interface publique.
- **Authentification** : mettez en œuvre l'authentification (par exemple, clés API ou OAuth) pour les déploiements de production.
- **CORS** : configurez les politiques de partage des ressources entre origines (CORS) pour restreindre l'accès.
- **HTTPS** : utilisez HTTPS en production pour chiffrer le trafic.

### Bonnes pratiques

Voici également quelques bonnes pratiques à suivre lors de l'implémentation de la sécurité dans votre serveur MCP de streaming :

- Ne faites jamais confiance aux requêtes entrantes sans les valider.
- Surveillez les accès et les erreurs sans consigner d'identifiants ni de données sensibles.
- Mettez régulièrement à jour les dépendances afin de corriger les vulnérabilités de sécurité.

### Difficultés

Vous rencontrerez certaines difficultés lors de l'implémentation de la sécurité dans les serveurs MCP de streaming :

- Trouver un équilibre entre sécurité et facilité de développement
- Assurer la compatibilité avec différents environnements clients

## Migration de SSE vers HTTP diffusable

Pour les applications utilisant le transport HTTP+SSE historique, migrez vers Streamable
HTTP. Les événements envoyés par le serveur (SSE) restent un format de réponse dans Streamable HTTP.

### Pourquoi effectuer la mise à niveau ?

Utilisez Streamable HTTP moderne pour les serveurs MCP distants. SSE peut toujours encoder
la progression dans une réponse POST ; ce n'est pas une raison pour conserver le transport
HTTP+SSE autonome obsolète ni une session de protocole.

### Étapes de migration

Voici comment migrer de HTTP+SSE vers Streamable HTTP :

- **Mettez à jour le serveur** vers l'application HTTP sans état présentée dans la solution incluse.
- **Verrouillez la version du client** sur `2026-07-28` et détectez explicitement les capacités réelles.
- **Ajoutez un rappel de progression** à chaque appel d'outil de longue durée.
- **Testez le contrat réseau** : métadonnées de requête, en-têtes de routage, résultats complets,
  erreurs de version non prise en charge et vérifications de Host/Origin.

### Maintenir la compatibilité

Ces exemples rejettent la négociation historique au lieu de rétrograder silencieusement.
Migrez les clients et les serveurs ensemble. Si un point de terminaison distinct de compatibilité
en production est nécessaire, isolez-le et documentez sa mise hors service ; il ne fait pas
partie de ces exemples conformes aux spécifications actuelles.

### Défis

Veillez à relever les défis suivants pendant la migration :

- S'assurer que tous les clients sont mis à jour
- Gérer les différences dans la livraison des notifications

### Exercice : créer votre propre application MCP de streaming

**Scénario :**
Créez un serveur MCP et un client où le serveur traite une liste d'éléments (par exemple, des fichiers ou des documents) et envoie une notification pour chaque élément traité. Le client doit afficher chaque notification dès sa réception.

**Étapes :**

1. Implémentez un outil serveur qui traite une liste et envoie des notifications pour chaque élément.
2. Implémentez un client avec un rappel de progression propre à chaque appel pour afficher les mises à jour.
3. Testez votre implémentation en exécutant le serveur et le client, puis observez les notifications.

[Solution](./solution/README.md)

## Résumé

Streamable HTTP envoie des requêtes autonomes et peut renvoyer des notifications
de progression pendant le traitement d'une requête. Les exemples locaux en boucle
locale nécessitent des mesures de sécurité supplémentaires avant tout déploiement distant.

## Vérifiez votre compréhension

Où arrivent les notifications de progression propres à une requête ? Dans le flux de réponse
de la requête qui les a générées, avant sa réponse finale.

## Pour aller plus loin et prochaine étape

Pour poursuivre votre exploration du streaming MCP et approfondir vos connaissances, cette section propose des ressources supplémentaires et des prochaines étapes pour créer des applications plus avancées.

### Pour aller plus loin

- [Microsoft : Lire les flux de réponse HTTP dans .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft : Événements envoyés par le serveur (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft : CORS dans ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests : requêtes en streaming](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Prochaine étape

- Essayez de créer des outils MCP plus avancés qui utilisent le streaming pour l'analyse en temps réel, les discussions ou l'édition collaborative.
- Explorez l'intégration du streaming MCP avec des frameworks frontend (React, Vue, etc.) pour des mises à jour de l'interface en direct.
- Ensuite : [Déboguer avec MCP Inspector](../13-mcp-inspector/README.md).
- Facultatif : [Utiliser Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->