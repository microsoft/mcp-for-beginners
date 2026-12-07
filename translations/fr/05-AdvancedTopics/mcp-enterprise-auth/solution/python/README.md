# Authentification d’entreprise en Python

> Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Exécutez la délégation utilisateur, l’extension des identifiants client et
l’autorisation gérée par l’entreprise (Enterprise-Managed Authorization) avec un IdP local, un serveur d’autorisation MCP local et deux
serveurs MCP locaux. Lisez d’abord le [présentation de la leçon](../../README.md).

> [!CAUTION]
> Il s’agit de composants pédagogiques, pas de code de production. Ils signent les jetons avec
> des clés ES256 éphémères générées en mémoire, utilisent une horloge fixe et acheminent les
> requêtes « HTTP » par des appels de fonction. Ils ne publient pas de JWKS, ne font pas tourner
> les clés, ne stockent pas les secrets en toute sécurité et n’ouvrent pas de socket. Utilisez votre fournisseur d’identité et
> la prise en charge OAuth du SDK MCP dans les déploiements réels.

## Prérequis et configuration

Utilisez Python 3.13.17. Dans ce répertoire :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sur macOS/Linux, activez avec `source .venv/bin/activate` à la place.
La seule version verrouillée est le SDK MCP 2.3.0. Il installe aussi PyJWT et `cryptography`, que
les composants pédagogiques utilisent pour signer les jetons. Pour exécuter les tests avec pytest, installez aussi
`"pytest>=9.2.0,<10"`. Le lanceur `unittest` de la bibliothèque standard fonctionne également.

## Exécuter

```powershell
python -W error demo.py
```

La démo exécute huit scénarios et affiche un rapport JSON. Le rapport ne
contient jamais de jeton. Comparez-le à la
[sortie attendue](../../README.md#expected-output).

Pour régénérer les transcriptions HTTP dans `../../transcripts`, exécutez :

```powershell
python -W error demo.py --write-transcripts
```

Un test compare les transcriptions enregistrées à une nouvelle sortie ; régénérez-les
donc chaque fois que vous modifiez un composant pédagogique.

## Vérifier

```powershell
python -W error -m pytest -q
```

Ou, sans pytest :

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Attendez-vous à 33 tests réussis. Ils n’ont pas besoin du réseau : un test désactive les sockets et
exécute tous les scénarios. Chaque test se termine par un audit qui vérifie chaque jeton émis ou
accepté par rapport aux limites définies dans la configuration ; ainsi, un flux qui élargit
l’accès fait échouer le test qui l’a exécuté. Consultez
[Vérifier le comportement](../../README.md#verify-the-behavior) pour voir les tests associés
à chaque critère.

## Contenu de ce répertoire

| Fichier | Fonction |
| --- | --- |
| `idp.py` | IdP d’entreprise. Authentifie les utilisateurs, puis échange un jeton ID contre un ID-JAG (RFC 8693) selon la stratégie de groupe. |
| `authorization_server.py` | Serveur d’autorisation MCP avec un émetteur comportant un chemin. Prend en charge `authorization_code` avec PKCE, `refresh_token`, `client_credentials` et l’octroi de jeton porteur JWT pour les ID-JAG. Refuse les jetons d’actualisation sauf si cela est configuré. |
| `resource_server.py` | Couche HTTP du serveur MCP. Vérifie `typ`, `iss`, `aud`, le périmètre et les en-têtes `Mcp-Method` et `Mcp-Name`, et fournit les métadonnées de la ressource protégée. |
| `discovery.py` | Crée les URL de métadonnées dans l’ordre SEP-2351 et vérifie les métadonnées `issuer`. |
| `client.py` | Les trois clients : délégation utilisateur, service et agent EMA. Inclut également la vérification RFC 9207, la négociation d’extension, le mécanisme de repli et les identifiants indexés par émetteur. |
| `world.py` | Relie les parties dans un même environnement en mémoire, achemine les requêtes selon l’hôte et le chemin, et refuse tout hôte qu’il ne gère pas. |
| `tokens.py` | Fonctions d’aide pédagogiques uniquement pour signer et vérifier des JWT. |
| `wire.py` | Types de requête et de réponse de forme HTTP simplifiés. |
| `asgi.py` | Un adaptateur ASGI qui permet aux fournisseurs OAuth du SDK MCP d’appeler les composants pédagogiques dans le processus. |
| `demo.py` | Exécute les scénarios, affiche le rapport et génère les transcriptions. |
| `test_enterprise_auth.py` | Les tests. |

## Essayer un autre réglage de composant pédagogique

`world.build_world()` accepte des arguments nommés qui modifient un seul élément à la fois.
Par exemple, désactivez le profil ID-JAG dans les métadonnées du serveur d’autorisation
et fournissez un client de repli à l’agent EMA. Dans ce répertoire :

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Sortie attendue :

```text
200 ['fallback:authorization_code']
```

Sans `fallback=`, l’agent lève `ExtensionUnavailable` avant d’envoyer
toute requête de jeton. Consultez `build_world` dans `world.py` pour découvrir les autres réglages, comme
`metadata_location`, `issue_refresh_tokens`, `include_iss` et
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->