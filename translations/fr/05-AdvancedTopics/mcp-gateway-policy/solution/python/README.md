# Passerelle de stratégie en Python

> Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Exécutez une passerelle de stratégie, un serveur MCP et un simulacre de fournisseur sur l’interface de bouclage, puis
observez un client hôte répliquer les en-têtes, élargir les portées, transporter une trace et réessayer une
écriture perdue en toute sécurité. Consultez d’abord la [présentation de la leçon](../../README.md).

## Prérequis et configuration

Utilisez Python 3.13.17. Dans ce répertoire :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sur macOS/Linux, activez avec `source .venv/bin/activate` à la place.
La seule version épinglée est MCP SDK 2.3.0. Le labo importe également `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt` et `opentelemetry-api`, que
cette version du SDK installe.

## Exécution

```powershell
python -W error client.py
```

Le client démarre le fournisseur, le serveur MCP et la passerelle sur des ports de bouclage
libres, exécute une démonstration pas à pas et affiche cinq lignes JSON. Comparez-les
avec la [sortie attendue](../../README.md#run-the-lab).

Pour laisser la pile en cours d’exécution afin de pouvoir envoyer vos propres requêtes, lancez
`python gateway.py --port 8765`. Cette commande affiche l’URL de la passerelle et l’émetteur du labo,
puis s’exécute jusqu’à ce que vous appuyiez sur Ctrl+C. Dans un autre terminal de ce répertoire, générez un
jeton de labo pour cette passerelle :

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Envoyez-le en tant que `Authorization: Bearer <token>` avec les en-têtes de routage décrits dans
la leçon. La passerelle rejette toute requête contenant un en-tête `Origin`,
utilisez donc un client non navigateur tel que `curl`.

## Fichiers

| Fichier | Contenu |
| --- | --- |
| `gateway.py` | La passerelle de stratégie, l’assistant `running_stack()` et le défaut de réponse supprimée. |
| `server.py` | `MCPServer` avec `get_forecast` et `book_slot`, `BookingStore` idempotent et `ProviderStub`. |
| `client.py` | `HostClient` : réplication des en-têtes, élargissement limité des portées, contexte de trace et nouvelles tentatives sûres. |
| `tokens.py` | L’émetteur du labo : jetons HS256, hiérarchie des portées, consentement et échange de codes avec `iss`. |
| `tracing.py` | Analyse syntaxique de `traceparent` W3C, filtrage des bagages et journal des spans en mémoire. |
| `test_gateway.py` | 44 tests regroupés par critère. |

## Vérification

```powershell
python -W error -m unittest -v test_gateway
```

Attendez-vous à 44 tests réussis. Ils sont hors ligne et se lient uniquement à `127.0.0.1` sur
des ports éphémères. `python -m pytest -q` exécute les mêmes tests.

| Classe de test | Critère |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name` et la version du protocole correspondent au corps ; `tools/list` sans `Mcp-Name` est accepté. |
| `McpParamTests` | Annotation `Region` valide, annotations invalides et divergences entre les en-têtes et le corps. |
| `AuthorizationTests` | Les échecs d’émetteur, d’audience, d’expiration et de signature (401) sont distincts des échecs de portée (403) ; les en-têtes ne donnent jamais l’autorisation. |
| `StepUpTests` | Défi, consentement, union des portées, une nouvelle tentative, refus, nouvelles tentatives limitées et `iss` RFC 9207. |
| `TraceTests` | Même ID de trace et liens de parenté jusqu’au fournisseur, conservés `tracestate`, bagages sensibles supprimés. |
| `DroppedResponseTests` | Une nouvelle requête avec la même clé d’opération crée une seule réservation. |
| `DemoTests` | `client.py` affiche la sortie documentée dans la leçon. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->