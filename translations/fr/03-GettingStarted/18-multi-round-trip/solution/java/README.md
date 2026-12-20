# Client Java d’élicitation en mode URL

> Cette leçon reprend [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Il s’agit d’un portage Java de `url_client.py`, le client de la leçon du
[atelier sur le mode URL](../../README.md#run-the-url-mode-lab). Il utilise uniquement l’API moderne
API (`io.modelcontextprotocol.modern`) du SDK officiel
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
et communique avec le serveur Python `url_server.py`. Il n’y a pas de serveur Java pour cet atelier.

Le client affiche le nom du serveur, l’URL complète et l’hôte de destination, puis
demande confirmation avant d’ouvrir quoi que ce soit. Il n’envoie jamais de requête à l’URL elle-même et
ne découvre le résultat qu’en réessayant l’appel d’origine `tools/call`.

## Prérequis

- Temurin JDK 25 (testé avec la version 25.0.5.1+2) et Maven 3.9.x.
- L’environnement de la [solution Python](../python/README.md) qui exécute
  `url_server.py` et la vérification de parité.

## Compilation et tests

Dans `solution/java`:

```powershell
mvn -B -ntp verify
```

Attendez-vous à `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` et
`BUILD SUCCESS`. La compilation écrit `target/url-client.jar`.

## Exécution

Avec STDIO, le client démarre `../python/url_server.py` avec `python` à partir de
votre `PATH`. Activez l’environnement Python, puis dans `solution/java`:

```powershell
java -jar target/url-client.jar
```

Ajoutez `--python <path>` pour utiliser un autre interpréteur, `--no-browser` pour afficher l’
URL au lieu d’ouvrir un navigateur, ou `--city` pour changer de ville.

Saisissez `open`. Votre navigateur par défaut ouvre la page. Connectez-vous sous le nom de `local-process`,
saisissez une clé fictive telle que `demo-key-12345`, puis sélectionnez **Connect**. Revenez au
terminal et appuyez sur Entrée.

Pour HTTP, démarrez le serveur dans `solution/python` avec son environnement activé :

```powershell
python -W error url_server.py --http
```

Puis, dans un autre terminal dans `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Le client envoie `Bearer local-alice`, connectez-vous donc à la page sous le nom de `local-alice`.
Cette exécution utilisait `--no-browser`, et la touche Entrée a été pressée une fois avant que l’étape du navigateur
soit terminée. Le port et l’ID du lien diffèrent à chaque exécution :

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

Redémarrez le serveur, exécutez de nouveau le client et saisissez `decline` pour constater un résultat clairement
non réussi :

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Vérifier la parité avec le client Python

Avec l’environnement Python activé, dans `solution/java`, après la compilation :

```powershell
python -W error parity_check.py
```

Attendez-vous à `Ran 6 tests` et `OK`. Chaque scénario démarre un nouveau `url_server.py`,
car le serveur se souvient de la clé associée à une connexion. Le script saisit les
réponses de l’utilisateur et joue le rôle du navigateur : il charge la page, puis envoie le formulaire avec
le propre `Origin`. Aucun véritable navigateur ne s’ouvre. Les tests démontrent que :

- `test_http_open_connect_and_retry`: une fois les ports et les ID de lien masqués, les transcriptions
  Java et Python sont identiques. Les deux affichent le consentement, une
  nouvelle tentative anticipée, l’étape du navigateur, puis `complete:`.
- `test_http_decline`: transcriptions identiques se terminant par `error: decline:`.
- `test_http_unrecognized_answer_cancels`: transcriptions identiques ; une
  réponse non reconnue annule l’opération et n’ouvre jamais le navigateur.
- `test_stdio_open_connect_and_retry`: transcriptions identiques sur STDIO, avec
  la `local-process` connexion.
- `test_unknown_result_type_is_invalid_not_complete`: un proxy modifie le
  dernier `resultType` en `mystery`, et le client Java échoue au lieu d’
  afficher un résultat.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: un proxy supprime le
  dernier `resultType`, et le client Java accepte le résultat comme complet.
  Voir [Ce que le SDK Java fait et ne fait pas ici](#what-the-java-sdk-does-and-doesnt-do-here).

Les tests JUnit dans `UrlClientTest` couvrent l’inspection des URL, l’échappement des caractères de contrôle
et des caractères ressemblants, le consentement et la prévention de l’ouverture répétée d’un lien.

## Étapes de l’exercice et éléments de preuve

Voici les six étapes de l’exercice de parité Java de la leçon.

1. **Annoncer `elicitation.url` à chaque requête.** Le client enregistre uniquement
   un gestionnaire d’URL avec `ToolSpec.urlElicitation`, et le SDK construit les capacités du client pour chaque
   requête à partir des gestionnaires enregistrés. `url_server.py`
   refuse une requête sans `elicitation.url` avec `-32021` avant de créer
   un lien, de sorte que le premier appel et la nouvelle tentative anticipée le démontrent tous deux.
2. **Afficher le serveur, l’URL complète et l’hôte, puis demander confirmation.** Voir
   `UrlModeUser.consent`; les transcriptions correspondent à celles du client Python.
3. **Ouvrir uniquement après `open`.** Seul `open` appelle `java.awt.Desktop.browse` (ou
   affiche l’URL avec `--no-browser`). Le client ne contient aucun chemin de code qui envoie
   une requête à l’URL. `onlyOpenStartsTheBrowser` vérifie la règle de consentement.
4. **Réessayer l’appel d’origine.** Chaque `callOnce()` envoie une nouvelle requête JSON-RPC
   avec un nouvel ID. La nouvelle tentative conserve les mêmes arguments, le `requestState`,
   exact et `inputResponses.connect`. Le serveur accepte l’état scellé, qu’il
   associe à l’appelant et aux arguments, puis termine l’opération.
5. **Rejeter un `resultType`.** inconnu Le SDK le fait, comme le montre
   `test_unknown_result_type_is_invalid_not_complete` . Un
   `resultType` absent est une lacune connue, décrite ensuite.
6. **Afficher les mêmes lignes que le client Python.** Les quatre tests de transcription
   comparent la sortie complète, y compris les lignes `complete:` et `error: decline:` .

## Ce que le SDK Java fait et ne fait pas ici

- **Le fait:** `ToolSpec.callOnce()` renvoie soit un `CallToolResult` soit un
  `InputRequiredResult`, si bien que le client exécute lui-même les tours et affiche chaque
  `input_required` ligne, comme le client Python. `call()` exécuterait les tours
  pour vous par l’intermédiaire du gestionnaire enregistré ; voir
  [Exécuter les tours soi-même](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Le fait:** Chaque requête déclare uniquement les modes d’élicitation pour lesquels elle dispose d’un
  gestionnaire. Ce client déclare uniquement le mode URL. Le client Python déclare les modes form
  et URL ensemble, car son SDK annonce les deux pour un seul rappel.
- **Ne fait pas:** Rejeter un `resultType`absent. Depuis le 2026-07-28, un résultat
  comprend `resultType`, et un client considère une valeur absente comme `complete` uniquement
  pour les serveurs utilisant des versions antérieures. Java SDK 2.2.0 décode une valeur absente comme
  `complete` pour tous les serveurs, et les enregistrements décodés n’indiquent pas si cette valeur
  était absente ; ce client ne peut donc pas effectuer cette vérification. `url_client.py` la rejette.
- **Différent par conception:** Une fin de saisie dans le terminal compte comme `cancel`.
  Le client Python s’arrête avec une `EOFError`.
- **Différent par conception:** Le client analyse les URL avec `java.net.URI`, qui
  est plus strict que le `urlsplit`de Python. Il annule une URL qui `URI` ne peut pas être analysée.
  Il lit l’hôte dans l’autorité brute ; les hôtes non ASCII déclenchent donc toujours l’
  avertissement Punycode.
- **NON VÉRIFIÉ:** Ouvrir un véritable navigateur avec `Desktop.browse`. Les vérifications automatisées
  utilisent `--no-browser`, donc aucun navigateur ne démarre.
- **Non couvert:** Un serveur Java en mode URL, le mode form, les tâches et d’autres
  extensions.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->