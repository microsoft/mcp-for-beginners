# Observați un endpoint găzduit fără a presupune revizia acestuia

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Laboratorul local de migrare demonstrează comportamentul din iulie al cursului. Un serviciu găzduit este
o observație separată, nu o garanție. Aceste capturi datate arată endpointul public
[Microsoft Learn MCP endpoint](https://github.com/MicrosoftDocs/mcp) care răspunde unui
client SDK. Nu s-a apelat niciun instrument, nu au fost furnizate date de autentificare și nu a fost folosită nicio resursă cu plată
din partea utilizatorului.

## Observat la 5 decembrie 2026

Client: Python 3.13.14, `mcp==2.3.0`, Windows. Endpoint:
`https://learn.microsoft.com/api/mcp`.

| Început UTC | Mod și dovezi | Rezultat | Ce demonstrează |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Modern obligatoriu](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), o `server/discover` solicitare cu iulie `_meta` | HTTP 200 cu JSON-RPC `-32601`: `Method 'server/discover' is not available.` Clientul se închide cu codul 1 și nu trimite niciun `initialize`. | Această sondare nu a stabilit compatibilitatea cu versiunea din iulie. Succesul HTTP nu înseamnă succes RPC. Eroarea, luată singură, nu identifică o revizie mai veche. |
| 01:47:56.823829 | [Legacy explicit](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), o conexiune separată cu `initialize`, `notifications/initialized`și `tools/list` | Handshake-ul a solicitat 2025-11-25, iar serverul a selectat **2025-06-18**. Singura pagină de catalog a listat `microsoft_docs_search`, `microsoft_code_sample_search`și `microsoft_docs_fetch`, fără cursor următor. | Conexiunea capturată a folosit 2025-06-18. Listarea instrumentelor nu demonstrează executarea lor, comportamentul din iulie, livrarea notificărilor sau compatibilitatea cu extensiile. |

Eșecul modului modern este un caz de incompatibilitate așteptat pentru această observație datată,
nu o permisiune de a reveni în tăcere la o versiune inferioară. A doua comandă de mai jos este o alegere explicită și separată
de compatibilitate. Un răspuns HTTP 401 sau 403 indică o eroare de autorizare,
nu este o dovadă a folosirii unui protocol mai vechi; observatorul ridică o eroare în loc să înregistreze o
observație legacy reușită.

Acestea sunt cadre JSON-RPC decodate și observații privind starea HTTP, nu o captură de pachete
. `event` înregistrările sunt note ale recorderului. SDK-ul legacy a încercat și operațiunile de întreținere a transportului;
două înregistrări cu starea HTTP 405 nu au nicio metodă RPC și
nu identifică o revizie de protocol. Niciuna dintre urme nu înregistrează acreditări HTTP,
cookie-uri sau identificatori de sesiune.
Instrucțiunile serverului și descrierile instrumentelor din captură sunt date nefiabile,
nu instrucțiuni pentru cititor și nici permisiunea de a apela instrumente.

## Reproduceți în mod deliberat

Laboratorul obișnuit și CI rămân offline. După
[configurarea Python](../solution/python/README.md#prerequisites-and-setup), executați din
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Pentru observația de mai sus, așteptați codul de ieșire **1**, `Wire evidence: unproven`,
și eroarea de descoperire. Nu reîncercați automat în modul legacy. Pentru a face o
observație legacy independentă în mod deliberat:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Așteptați codul de ieșire **0** și
`Wire evidence: legacy (initialize negotiated 2025-06-18)` pentru versiunea capturată a serviciului.
Ambele comenzi au o limită totală de 45 de secunde și salvează marcajele temporale UTC, versiunile clientului și cadrele. Observatorul
are un endpoint public fix, nicio opțiune pentru acreditări și nicio cale
de `tools/call` fișier.
Fără `--live`, eșuează înainte de conectare sau de scrierea unei observații.

Păstrați un fișier nou, datat, la fiecare reverificare; nu suprascrieți capturile istorice pentru a face un test să treacă.
Clasificați orice rezultat modificat pe baza dovezilor de pe fir.

## Verificați offline

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` folosește omologi loopback pentru a verifica refuzul, listarea legacy explicită,
erorile de autorizare și activarea explicită pentru utilizare live. De asemenea, citește capturile incluse în depozit
și demonstrează că **niciunul** nu îndeplinește `require_modern`. Aceste verificări rulează
în CI-ul exemplului, fără nicio solicitare către Microsoft Learn. Ele protejează interpretarea
dovezilor datate, nu disponibilitatea continuă a serviciului live.

## Limite

- Cele două exemple găzduite de Foundry Toolbox rămân **NEVERIFICATE**: nu a fost folosit niciun endpoint de proiect și nicio acreditare reală. Consultați
  lecția 3.16 [și](../../16-foundry-toolbox/README.md)
  lecția avansată despre Foundry [.](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Acesta este clientul Python conectat la un singur server public la distanță, nu o certificare pentru Inspector,
  VS Code, un browser, un tenant autentificat sau mai multe gazde.
- Anunțurile `listChanged` nu dovedesc că a fost livrată o notificare.
  Funcționalitățile Tasks și Apps, autorizarea și executarea instrumentelor nu au fost testate de la distanță.
- Observația din [3 decembrie](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  este păstrată ca istoric; aceste capturi adaugă dovezi reproductibile fără
  a schimba ținta din iulie a cursului.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->