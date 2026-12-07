# Client d’élicitation en mode URL en Java

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Il s’agit d’un portage Java de `url_client.py`, le client de la leçon
[atelier en mode URL](../../README.md#run-the-url-mode-lab). Il utilise uniquement l’
API moderne (`io.modelcontextprotocol.modern`) de la version officielle du
[SDK Java MCP 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
et communique avec le serveur Python `url_server.py`. Il n’y a pas de serveur Java pour cet atelier.

Le client affiche le nom du serveur, l’URL complète et l’hôte de destination, puis
demande confirmation avant d’ouvrir quoi que ce soit. Il n’envoie jamais de requête à l’URL elle-même, et
il ne connaît le résultat qu’en réessayant l’appel d’origine `tools/call`.

## Prérequis

- JDK Temurin 25 (vérifié avec la version 25.0.5.1+2) et Maven 3.9.x.
- L’ [solution Python](../python/README.md) environnement, qui exécute
  `url_server.py` et la vérification de parité.

## Compiler et tester

Dans `solution/java`:

```powershell
mvn -B -ntp verify
```

Attendez-vous à `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` et
`BUILD SUCCESS`. La compilation écrit `target/url-client.jar`.

## Exécuter

Via STDIO, le client démarre `../python/url_server.py` avec `python` depuis
votre `PATH`. Activez l’environnement Python, puis, dans `solution/java`:

```powershell
java -jar target/url-client.jar
```

Ajoutez `--python <path>` pour utiliser un autre interpréteur, `--no-browser` pour afficher l’
URL au lieu d’ouvrir un navigateur, ou `--city` pour changer de ville.

Saisissez `open`. Votre navigateur par défaut ouvre la page. Connectez-vous en tant que `local-process`,
saisissez une clé fictive telle que `demo-key-12345`, puis sélectionnez **Connecter**. Revenez au
terminal et appuyez sur Entrée.

Pour HTTP, démarrez le serveur dans `solution/python` avec son environnement activé :

```powershell
python -W error url_server.py --http
```

Puis, dans un autre terminal, dans `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Le client envoie `Bearer local-alice`, alors connectez-vous à la page en tant que `local-alice`.
Cette exécution a utilisé `--no-browser`, et vous avez appuyé une fois sur Entrée avant que l’étape du navigateur
soit terminée. Le port et l’ID de lien diffèrent à chaque exécution :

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

Redémarrez le serveur, relancez le client et saisissez `decline` pour voir un
échec clair :

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Vérifier la parité avec le client Python

Avec l’environnement Python activé, dans `solution/java`, après la compilation :

```powershell
python -W error parity_check.py
```

Attendez-vous à `Ran 6 tests` et `OK`. Chaque scénario démarre une nouvelle session `url_server.py`,
car le serveur mémorise une clé connectée. Le script saisit les
réponses et joue le rôle du navigateur : il charge la page, puis envoie le formulaire avec
le propre `Origin`de la page. Aucun vrai navigateur ne s’ouvre. Les tests démontrent :

- `test_http_open_connect_and_retry`: une fois les ports et les ID de lien masqués, les
  transcriptions Java et Python sont identiques. Les deux montrent le consentement, une tentative anticipée, l’étape du navigateur, puis
  un nouvel essai `complete:`.
- `test_http_decline`: des transcriptions identiques qui se terminent par `error: decline:`.
- `test_http_unrecognized_answer_cancels`: des transcriptions identiques ; une
  réponse non reconnue annule l’opération et n’ouvre jamais le navigateur.
- `test_stdio_open_connect_and_retry`: des transcriptions identiques via STDIO, avec
  la `local-process` connexion.
- `test_unknown_result_type_is_invalid_not_complete`: un proxy modifie la valeur
  finale `resultType` en `mystery`, et le client Java échoue au lieu d’
  afficher un résultat.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: un proxy supprime la valeur
  finale `resultType`, et le client Java accepte le résultat comme complet.
  Consultez [Ce que le SDK Java fait et ne fait pas ici](#what-the-java-sdk-does-and-doesnt-do-here).

Les tests JUnit dans `UrlClientTest` couvrent l’inspection des URL, l’échappement des caractères de contrôle
et des caractères ressemblants, le consentement et le fait de ne pas ouvrir un lien deux fois.

## Étapes de l’exercice et éléments probants

Voici les six étapes de l’exercice de parité Java de la leçon.

1. **Annoncer `elicitation.url` à chaque requête.** Le client enregistre uniquement
   un gestionnaire d’URL avec `ToolSpec.urlElicitation`, et le SDK construit les capacités client de chaque
   requête à partir des gestionnaires enregistrés. `url_server.py`
   refuse une requête sans `elicitation.url` avec `-32021` avant de créer
   un lien, ce qui le démontre à la fois pour le premier appel et la tentative anticipée.
2. **Afficher le serveur, l’URL complète et l’hôte, puis demander.** Voir
   `UrlModeUser.consent`; les transcriptions correspondent à celles du client Python.
3. **N’ouvrir qu’après `open`.** Seul `open` appelle `java.awt.Desktop.browse` (ou
   affiche l’URL avec `--no-browser`). Le client n’a aucun chemin de code qui envoie
   une requête à l’URL. `onlyOpenStartsTheBrowser` vérifie la règle de consentement.
4. **Réessayer l’appel d’origine.** Chaque `callOnce()` envoie une nouvelle requête JSON-RPC
   avec un nouvel ID. La nouvelle tentative conserve les mêmes arguments, le `requestState`,
   même `inputResponses.connect`, ainsi que le serveur accepte l’état scellé, qu’il
   lie à l’appelant et aux arguments, puis termine l’opération.
5. **Rejeter un `resultType`.** Le SDK le fait, comme
   `test_unknown_result_type_is_invalid_not_complete` le montre. Une valeur absente
   `resultType` est une lacune connue, décrite plus loin.
6. **Afficher les mêmes lignes que le client Python.** Les quatre tests de transcription
   comparent la sortie complète, y compris les lignes `complete:` et `error: decline:` .

## Ce que le SDK Java fait et ne fait pas ici

- **Oui:** `ToolSpec.callOnce()` renvoie soit un `CallToolResult` soit une
  `InputRequiredResult`, donc le client exécute lui-même les tours et affiche chaque
  `input_required` ligne, comme le client Python. `call()` exécuterait les tours
  à votre place via le gestionnaire enregistré ; voir
  [Exécuter les tours soi-même](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Oui:** Chaque requête ne déclare que les modes d’élicitation pour lesquels il existe un
  gestionnaire. Ce client ne déclare que le mode URL. Le client Python déclare les modes formulaire
  et URL ensemble, car son SDK annonce les deux pour un seul rappel.
- **Non:** Rejeter une valeur `resultType`absente. Depuis 2026-07-28, un résultat
  inclut `resultType`, et un client considère une valeur absente comme `complete` valide uniquement
  pour les serveurs sur des révisions antérieures. Le SDK Java 2.2.0 décode une valeur absente comme
  `complete` pour tous les serveurs, et les enregistrements décodés n’indiquent pas si elle
  était absente ; ce client ne peut donc pas effectuer cette vérification. `url_client.py` la rejette.
- **Différent par conception:** La fin de l’entrée au terminal compte comme `cancel`.
  Le client Python s’arrête avec une `EOFError`.
- **Différent par conception:** Le client analyse les URL avec `java.net.URI`, ce qui
  est plus strict que l’analyseur de Python `urlsplit`. Il annule une URL qui `URI` ne peut pas être analysée.
  Il lit l’hôte depuis l’autorité brute, ainsi les hôtes non ASCII reçoivent quand même l’avertissement
  Punycode.
- **NON VÉRIFIÉ:** Ouverture d’un vrai navigateur avec `Desktop.browse`. Les vérifications automatisées
  utilisent `--no-browser`, donc aucun navigateur ne démarre.
- **Non couvert:** Un serveur Java en mode URL, le mode formulaire, Tasks et d’autres
  extensions.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->