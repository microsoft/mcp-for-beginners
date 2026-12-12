# Observați un endpoint găzduit fără a-i presupune revizia

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Laboratorul local de migrare demonstrează comportamentul din iulie al cursului. Un serviciu găzduit este
o observație separată, nu o garanție. Aceste capturi datate arată endpointul public
[endpointul MCP Microsoft Learn](https://github.com/MicrosoftDocs/mcp) răspunzând unui
client SDK. Nu a fost apelat niciun instrument, nu au fost furnizate acreditări și nu a fost folosită nicio resursă
cu plată.

## Observat pe 5 decembrie 2026

Client: Python 3.13.14, `mcp==2.3.0`, Windows. Endpoint:
`https://learn.microsoft.com/api/mcp`.

| Început UTC | Mod și dovezi | Rezultat | Ce demonstrează |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Modern obligatoriu](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), o `server/discover` solicitare cu iulie `_meta` | HTTP 200 cu JSON-RPC `-32601`: `Method 'server/discover' is not available.` Clientul se închide cu codul 1 și nu trimite niciun `initialize`. | Această sondă nu a stabilit compatibilitatea cu versiunea din iulie. Succesul HTTP nu înseamnă, de unul singur, succes RPC. Eroarea, singură, nu identifică o revizie mai veche. |
| 01:47:56.823829 | [Legacy explicit](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), o conexiune separată cu `initialize`, `notifications/initialized`, și `tools/list` | Handshake-ul a solicitat 2025-11-25, iar serverul a selectat **2025-06-18**. Singura pagină de catalog a listat `microsoft_docs_search`, `microsoft_code_sample_search`, și `microsoft_docs_fetch`, fără cursor următor. | Conexiunea capturată a folosit 2025-06-18. Listarea instrumentelor nu demonstrează executarea lor, comportamentul din iulie, livrarea abonamentelor sau compatibilitatea cu extensiile. |

Eșecul versiunii moderne este un caz de nesuportare așteptat pentru această observație datată,
nu o permisiune de a reveni în tăcere la o versiune inferioară. A doua comandă de mai jos este o alegere de compatibilitate separată și
explicită. Un HTTP 401 sau 403 indică o eroare de autorizare,
nu o dovadă a unui protocol mai vechi; observatorul ridică o excepție în loc să înregistreze o
observație legacy reușită.

Acestea sunt cadre JSON-RPC decodificate și observații privind starea HTTP, nu o captură de
pachete. `event` Înregistrările sunt note ale instrumentului de înregistrare. SDK-ul legacy a încercat, de asemenea, operațiunile sale de
întreținere a transportului; două înregistrări cu starea HTTP 405 nu au nicio metodă RPC și
nu identifică o revizie de protocol. Niciuna dintre urme nu înregistrează acreditări HTTP,
cookie-uri sau identificatori de sesiune.
Instrucțiunile serverului și descrierile instrumentelor din captură sunt date nefiabile,
nu instrucțiuni pentru cititor și nici permisiunea de a apela instrumente.

## Reproduceți în mod deliberat

Laboratorul obișnuit și CI rămân offline. După
[configurarea Python](../solution/python/README.md#prerequisites-and-setup), rulați din
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Pentru observația de mai sus, așteptați-vă la codul de ieșire **1**, `Wire evidence: unproven`,
și la eroarea de descoperire. Nu reîncercați automat în modul legacy. Pentru a face în mod deliberat o
observație legacy independentă:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Așteptați-vă la codul de ieșire **0** și
`Wire evidence: legacy (initialize negotiated 2025-06-18)` pentru versiunea capturată a serviciului. Răspunsurile viitoare pot fi diferite. Ambele comenzi au o limită totală de 45 de secunde
și salvează marcajele de timp UTC, versiunile clientului și cadrele. Observatorul
are un endpoint public fix, nicio opțiune pentru acreditări și nicio
cale. `tools/call` Fără
acesta `--live`, eșuează înainte de a se conecta sau de a scrie o observație.

Păstrați un fișier nou, datat, atunci când verificați din nou; nu suprascrieți capturile istorice
pentru a face un test să treacă. Clasificați un rezultat schimbat pe baza dovezilor de pe fir.

## Verificați offline

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` folosește parteneri de testare loopback pentru a verifica refuzul, listarea legacy explicită,
erorile de autorizare și activarea opțională în timp real. De asemenea, citește
capturile comise în depozit și demonstrează că **niciuna** nu satisface `require_modern`. Aceste verificări rulează
în CI-ul exemplului, fără nicio solicitare către Microsoft Learn. Ele protejează interpretarea
dovezilor datate, nu disponibilitatea continuă a serviciului live.

## Limite

- Cele două exemple găzduite din Foundry Toolbox rămân **NEVERIFICATE**: nu a fost folosit niciun endpoint de proiect
  sau acreditare reală. Consultați [lecția 3.16](../../16-foundry-toolbox/README.md)
  și [lecția avansată Foundry](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Acesta este clientul Python conectat la un singur server public la distanță, nu un Inspector,
  VS Code, un browser, un tenant autentificat sau o certificare între gazde.
- Anunțarea `listChanged` nu dovedește că a fost livrată o notificare.
  Tasks, Apps, autorizarea și executarea instrumentelor nu au fost testate de la distanță.
- Observația din [3 decembrie](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  este păstrată ca istoric; aceste capturi adaugă dovezi reproductibile fără
  a schimba ținta din iulie a cursului.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->