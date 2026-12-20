# Cereri fără stare și handle-uri explicite

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Creați un coș pe serverul A, apoi adăugați un document pe serverul B. Un
gateway simplu cu round-robin alternează cererile fără rutare persistentă. Coșul este
date ale aplicației, nu o sesiune de protocol.

## Obiective de învățare

- Descoperiți un server prin STDIO și selectați o revizie de protocol acceptată.
- Trimiteți metadate independente pentru fiecare cerere și antete HTTP de rutare corespunzătoare.
- Transmiteți între apeluri un handle generat de server și autorizați fiecare utilizare.
- Înlocuiți Roots cu un argument de document inclus pe lista de permisiuni.
- Observați `resultType`, indicii private de cache și erorile de versiune în comunicație.

## Cerințe preliminare

Parcurgeți [primul server](../01-first-server/README.md) și
[primul client](../02-client/README.md). Alegeți o implementare locală:

| Limbaj | Mediu de execuție | SDK fixat | Instrucțiuni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Soluție Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Pachete modulare 2.4.0; adaptor Node 2.1.2 | [Soluție TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` și integrarea ASP.NET Core 2.4.1 | [C# soluție](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (API modernă) | [Soluție Java](solution/java/README.md) |
| Rust | Rust 1.100.1, ediția 2024 | `rmcp` 3.12.1 | [Soluție Rust](solution/rust/README.md) |

Nu sunt necesare resurse cloud, un API de model sau acreditări private. Primele
versiuni stabile ale SDK-urilor compatibile sunt documentate în
[tabelul versiunilor minime acceptate](../../working/mcp-2026-07-28-migration.md#sdk-support).
Aceste exemple fixează versiunile mai noi vizate de depozit, în loc să revină la acele
versiuni minime. Toate cele cinci servere trec aceleași verificări `test_protocol.py` și
`test_transcript.py` de comunicație. Portările Java și Rust acoperă doar schimbul de bază: descoperirea,
pentru fiecare cerere `_meta`, `-32022`, ordonarea `tools/list`,
și handle-ul coșului. Fișierele README enumeră elementele pe care nu le acoperă.

## Rulați exercițiul

În folderul soluției alese, urmați comenzile de configurare. Rulați mai întâi clientul:
acesta pornește un server STDIO real și sondează descoperirea, în loc să presupună că
fixarea versiunii unui pachet dovedește compatibilitatea. În modul HTTP, porniți serverul într-un terminal
și rulați clientul cu `--url http://127.0.0.1:8017/mcp` în altul.

Programul HTTP pornește într-un singur proces două ascultătoare MCP independente și un gateway.
Ambele ascultătoare partajează un spațiu de stocare limitat pentru aplicație. Se afișează:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Clientul creează un coș și transmite valoarea sa imprevizibilă `basket_id` către
`add_document` cu `document: "guide"`. Rezultatul include `guide`; în Python se
afișează `Created on A; continued on B` (ordinea poate fi inversată).
Testele de protocol verifică faptul că, în fiecare limbaj, crearea și continuarea ajung la
replici diferite.

Fiecare cerere HTTP conține `Mcp-Method`, `MCP-Protocol-Version`, iar pentru
`tools/call`, `Mcp-Name`. Gateway-ul păstrează aceste antete; SDK-ul le verifică
în raport cu anvelopa JSON-RPC. Metadatele conțin versiunea protocolului, capabilitățile clientului
și informațiile despre client pentru **fiecare** apel.

## Limite importante

> [!WARNING]
> Șirurile publice `Bearer local-alice` și `Bearer local-bob` sunt identități demonstrative,
> nu mecanisme de autentificare pentru producție. Orice utilizator local care le cunoaște se poate
> da drept oricare dintre identități. Toate ascultătoarele sunt asociate interfeței loopback, restricționează Host
> și acceptă doar antete `http` Origin pentru `localhost` sau `127.0.0.1`.
> . Valorile Origin goale, malformate și altele sunt respinse. Nu expuneți și nu redirecționați
> aceste endpointuri.

Limita procesului STDIO furnizează identitatea fixă `local-process`.
Nici `clientInfo` nici un argument al unui instrument nu stabilește identitatea. O acreditare HTTP demonstrativă
necunoscută este respinsă înainte de handler-ul SDK.

Un coș aparține creatorului său, expiră după cinci minute și conține doar chei de documente
incluse pe lista de permisiuni. O altă identitate nu îl poate folosi. Considerați
`basket_id` un tichet de revendicare, nu o cheie către coșul altcuiva: îi indică
serverului la ce coș vă referiți, dar nu dovedește că aveți permisiunea să îl folosiți. Serverul
verifică identitatea apelantului în raport cu proprietarul coșului la fiecare apel.
`../private.txt`
nu este o cale de acces: este o cheie necunoscută. Repetarea unei adăugări nu creează
duplicate. Spațiul de stocare păstrează cel mult 100 de coșuri active și este șters la repornire.

Acesta **nu este** un exemplu de persistență distribuită: procese separate ar
avea nevoie de o bază de date partajată cu autorizare și actualizări atomice. Crearea handle-ului
nu este idempotentă; nu o reîncercați orbește după un răspuns incert.

## Observați compatibilitatea, stocarea în cache și erorile

Rezultatele normale conțin `resultType: "complete"`. Rezultatele de descoperire/ale listelor expun
indicii de cache ale SDK-ului; în acest exercițiu, listele de instrumente au valoarea `ttlMs: 0`,
`cacheScope: "private"`. Nu implementează un cache și nu pretinde că izolează accesările din cache.
Nu partajați niciodată date specifice apelantului stocate în cache doar pentru că numele metodei
este același.

Testele trimit o revizie nesuportată într-un proces STDIO nou și așteaptă
`-32022`, apoi demonstrează o cerere HTTP validă după respingerea versiunii.
Clientul Python demonstrează, de asemenea, direct această recuperare doar pentru citire.
Negocierea automată din TypeScript permite doar `2026-07-28`; C# fixează acea revizie.
Niciunul nu revine în mod silențios la o negociere veche.

Aceleași teste verifică ordinea stabilă a instrumentelor, metadatele lipsă (`-32602`),
și antetele nominale care nu corespund (`-32020`), proprietatea privată, documentele nepermise
chei, adăugările repetate și metadatele HTTP ale clienților SDK reali. Un
înregistrator de test transparent redirecționează cererile către serverele SDK reale; nu
înlocuiește serverul MCP cu unul simulat. Cererile separate, fragmentate, trec direct prin
gateway fără înregistrator. La stocarea temporară a unei cereri, gateway-ul TypeScript
elimină antetele de încadrare primite, astfel încât `fetch` să încadreze următorul salt.

## Inspector și proveniența surselor

Folosiți comenzile Inspector 2.18.0 din README-ul limbajului. Selectați explicit modul
modern: modul implicit al Inspector este cel vechi. `tools/list` ar trebui să afișeze
`create_basket` și `add_document`; `tools/call create_basket` returnează un handle.
O comandă Inspector pornește un proces STDIO nou, așadar un handle nu persistă
între invocări CLI separate. Folosiți clientul SDK sau testele pentru acest flux.

Surse API documentate:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` și
  `src/mcp/server/mcpserver/server.py`
  ([versiune](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([sursă](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([sursă](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Consultați [regulile de versionare](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
și [registrul funcționalităților depreciate](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Rulările înregistrate și limitările sunt prezentate în [raportul de migrare](../../working/mcp-2026-07-28-migration.md).

## Ce urmează

Continuați cu [introducerea de către utilizator în mai multe runde](../18-multi-round-trip/README.md),
reveniți la [parcursul de învățare al modulului](../README.md#your-learning-path), sau studiați
[clienții direcți ai furnizorilor](../03-llm-client/README.md) pentru integrarea modelelor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->